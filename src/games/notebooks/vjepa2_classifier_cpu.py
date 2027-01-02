from re import T
import torchvision
import torchvision.transforms as transforms
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, models, transforms
import os 
import glob
import shutil
import math 

from peft import LoraConfig, get_peft_model, PeftModel 

model = None
home_dir = os.path.expanduser('~')
LOCAL_FILE_STORE = 'workspace/VJEPA2_FILES/demo/'
train_loss = 0.0
train_loss_past = []
test_loss = 0.0 
test_loss_past = []
pt_key = 'vitl'

output_path = os.path.join(home_dir, LOCAL_FILE_STORE, "vjepa2_vitl_ckpt_classifier.pt")
output_path_filenumber = 0
csv_output_pic_folder = 'train'
csv_output_pic_filenumber = 0 
load_checkpoint = False
save_checkpoint = False
model = None
model_peft = None
use_lora = True
lora_trim = 1 

criterion = None
optimizer = None
optimizer_flag = False

def checkpoint_options(load_checkpoint_in=False, save_checkpoint_in=False, size_key='vitl', foldername='train', lora_num=1):
    global load_checkpoint, save_checkpoint, output_path, csv_output_pic_folder, csv_output_pic_filenumber
    global output_path_filenumber, pt_key, lora_trim

    pt_key = size_key
    csv_output_pic_folder = foldername
    csv_path = os.path.join(home_dir, LOCAL_FILE_STORE, 'pic', csv_output_pic_folder , 'csv_' +  pt_key + '_' + foldername + '.csv*')
    i = glob.glob(csv_path + '*')
    if len(i) > 0:
        csv_output_pic_filenumber = highest_number(csv_path)
    output_path = os.path.join(home_dir, LOCAL_FILE_STORE, "vjepa2_" + size_key + "_ckpt_classifier.pt")
    i = glob.glob(output_path + '*')
    i.sort() 
    #print('output_path', i)
    if len(i) > 0:
        output_path_filenumber = highest_number(output_path) + 1  # len(i)
    output_path = os.path.join(home_dir, LOCAL_FILE_STORE, "vjepa2_" + size_key + "_ckpt_classifier.pt")
    load_checkpoint = load_checkpoint_in
    save_checkpoint = save_checkpoint_in
    #print(output_path, 'path set')

    lora_trim = lora_num 


def highest_number(search_name):
    j = glob.glob(search_name + "*")
    x_list = []
    for i in j:
        if i.endswith('.csv'):
            i = i[: - len('.csv')]
        j = i.split('/')[-1]
        try:
            ii = j.split('.')[-1]
            j = float(ii)
            x_list.append( int(j) )
        except ValueError:
            pass 
    x_list.sort()
    if len(x_list) < 1:
        x_list = [0]
    return x_list[-1]

def show_shape(in_dict, key):
    print('-----')
    if key in in_dict:
        print(key, in_dict[key])
        print(in_dict[key].shape)
    else:
        print('no key', key)
    print('-----')

def show_keys(in_dict):
    print('-----')
    print_dict = [k for k, v in in_dict.items()] 
    print(print_dict)
    print('from classifier file')
    print('-----')


def train_simple(model_input, linear_classifier, out_patch_features_pt):
    global train_loss, train_loss_past, criterion, optimizer, optimizer_flag, model_peft, model, output_path, lora_trim, use_lora 

    print('train_simple')
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
   
    if not optimizer_flag:

        if lora_trim <= 0:
            use_lora = False
        else:
            use_lora = True

        model = model_input
        
        for name, parameter in model.named_modules():
            if name.startswith('linear') and not use_lora:
                parameter.requires_grad = True
            else:
                parameter.requires_grad = False

        # Run this to look at the exact names of your linear layers
        target = []
        target_modules = []
        for name, module in model.named_modules():
            if isinstance(module, torch.nn.Linear):
                if module.requires_grad:
                    print('++', name)
                else:
                    print('+', name)
                target.append(name)
            else:
                print('|', name)

        print(lora_trim, 'lora_trim')
        if lora_trim > 0:
            target_modules = target[- lora_trim:]
            print(target_modules)
        elif lora_trim <= 0:
            #target_modules = target
            target_modules = []
            use_lora = False

        if use_lora:

            lora_path = load_lora_path()
            if (lora_path is not None) :
                model_peft = PeftModel.from_pretrained(model, lora_path, is_trainable=True)

            else:
                
                #if len(target_modules) == 0 and lora_trim > -1:
                #    target_modules = r".*linear|.*pooler\.cross_attention_block\.(xattn|mlp)\.(q|kv|fc1|fc2)|.*pooler\.blocks\.\d+\.(attn|mlp)\.(qkv|q|kv|query|key|value|proj|fc1|fc2)$"
                print(target_modules)

                peft_config = LoraConfig(
                    r=16,  # LoRA rank
                    lora_alpha=16,  # Scaling parameter
                    target_modules=target_modules,  # r".*pooler\.blocks\.\d+\.attn\.(qkv|q|kv|query|key|value|proj)$",
                    #target_modules=r".*encoder\.layer\.\d+\.attention\.(query|key|value|proj)$", #["query", "value"],  # Modules to inject adapters into
                    #modules_to_save=["classifier", "pooler"], 
                    lora_dropout=0.05,
                    bias="none",
                    #task_type="SEQ_CLS",  # Sequence classification task type
                )

                model_peft = get_peft_model(model, peft_config)
           
            #model_peft.print_trainable_parameters()
            model = model_peft
            

        if use_lora:
            for parameter in linear_classifier.parameters():
                parameter.requires_grad = True

            model.print_trainable_parameters()

        criterion = nn.CrossEntropyLoss()
        
        #trainable_params = [p for p in model.parameters() if p.requires_grad] + [p for p in linear_classifier.parameters() if p.requires_grad]
        
        if not use_lora:
            trainable_params = [p for p in model.parameters() if p.requires_grad]
        else:
            trainable_params = [p for p in model.parameters() if p.requires_grad] + [p for p in linear_classifier.parameters() if p.requires_grad]

        print('trainable_params')

        optimizer = optim.AdamW(
            #model.parameters()
            #filter(lambda p: p.requires_grad, model.parameters())
            trainable_params
            , lr=1e-4, weight_decay=0.01) ## lr=1e-3
            
        print('optimizer init')
    
        path = make_load_checkpoint_name(output_path)
        optimizer_input = load_simple(path, 'optimizer_state_dict')
        if optimizer_input is not None:
            optimizer.load_state_dict(optimizer_input)
            print('optimizer_input', path)

        optimizer_flag = True
    else:
        print('not optimizer init')

    model.to(device)
    #model.eval() # train() ## <-- must not specify bc of peft
    if use_lora:
        linear_classifier.to(device)
        linear_classifier.train()

    train_loss = 0.0
    for inputs, labels in  out_patch_features_pt  : ## test values
        inputs, labels = inputs.to(device), labels.to(device)
        
        #print(inputs.shape, labels.shape, 'inputs, labels')
        optimizer.zero_grad()
        if use_lora:
            outputs = model(inputs)
            out = linear_classifier(outputs)
        else:
            out = model(inputs)
        print(labels)
        loss = criterion(out, labels)
        loss.backward()
        optimizer.step()

        train_loss += loss.item() * inputs.size(0)
        
    epoch_train_loss = train_loss / len(out_patch_features_pt[0])
    print(f"Train Loss: {epoch_train_loss:.4f} len out_patch_features_pt = {len(out_patch_features_pt)}")
    train_loss_past.append(round(epoch_train_loss, 3))

    #print('past train_loss', train_loss_past )
    print_in_columns(train_loss_past)

    if save_checkpoint or True:
        if not use_lora:
            save_simple(model.state_dict(), optimizer.state_dict())
        if use_lora:
            save_simple(linear_classifier.state_dict(), optimizer.state_dict())
            save_lora(model)

    return model

def eval_simple(model, linear_classifier, out_patch_features_pt):

    ### This section needs development. Does not work as written ###

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    criterion = nn.CrossEntropyLoss()

    for _, param in model.named_parameters():
        param.requires_grad = False

    model.eval()
    test_loss = 0.0

    with torch.no_grad():
        for inputs, labels in out_patch_features_pt:
            inputs, labels = inputs.to(device), labels.to(device)
            
            outputs = model(inputs)
            out = linear_classifier(outputs)
            print(labels)
            
            loss = criterion(out, labels)
            test_loss += loss.item() * inputs.size(0)

    epoch_test_loss = test_loss / len(out_patch_features_pt[0])
    print(f"Train Loss: {epoch_test_loss:.4f} len(out_patch_features_pt) = {len(out_patch_features_pt)}")
    test_loss_past.append(round(epoch_test_loss, 3))
    csv_simple(test_loss_past, csv_output_pic_folder)
    print('past test_loss', test_loss_past)


def load_lora_path(path=None):
    global use_lora, output_path, output_path_filenumber
    if use_lora:
        if path is not None:
            output_path_local = path
        else:
            output_path_local = output_path
        if output_path_filenumber > 1:  ## <-- might be 0
            xstring = '0000000000'
            ystring = (xstring + str(highest_number(output_path_local)))[-5:]

            output_path_local = output_path + '.' + str( ystring ) # + str(output_path_filenumber)
        i = output_path_local.split('/')[-1]
        j = output_path_local.split('/')[:-1]
        output_path_local = '/'.join(j)  + '/lora.' + i 
        g = glob.glob(output_path_local + '*')
        print(g, highest_number(output_path_local), output_path_local, output_path_filenumber)
        if len(g) < 1:
            return None
        g.sort()
        if g[-1].endswith(str(highest_number(output_path_local))) or highest_number(output_path_local) == 0 :
            return g[-1]
        if len(g) == 1:
            return g[0]
    return None


def save_lora(peft_modal):
    global use_lora, output_path
    if not use_lora:
        return
    else:
        output_path_local = output_path
        if output_path_filenumber > 0:
            xstring = '0000000000'
            ystring = (xstring + str(highest_number(output_path_local)))[-5:]

            output_path_local = output_path + '.' + str(ystring)
        i = output_path_local.split('/')[-1]
        j = output_path_local.split('/')[:-1]
        output_path_local = '/'.join(j)  + '/lora.' + i
        try:
            peft_modal.save_pretrained(output_path_local)
        except KeyboardInterrupt:
            peft_modal.save_pretrained(output_path_local)
            exit() 

def save_simple(model_weights, optimizer_weights):
    global train_loss_past, output_path_filenumber, output_path, csv_output_pic_folder

    checkpoint = {
        'model_state_dict': model_weights,
        'optimizer_state_dict': optimizer_weights
    }

    output_path_local = output_path
    if output_path_filenumber > 0:
        xstring = '0000000000'
        ystring = (xstring + str(output_path_filenumber))[-5:]
        output_path_local = output_path + '.' +  ystring # str(output_path_filenumber)
    try:
        torch.save(checkpoint, output_path_local)
        print('save some model checkpoint')
        csv_simple(train_loss_past, csv_output_pic_folder)
    except KeyboardInterrupt:
        torch.save(checkpoint, output_path_local)
        csv_simple(train_loss_past, csv_output_pic_folder)
        exit() 
    

    
def load_simple(output_path, dict_name):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    if  os.path.exists(output_path):
        pretrained_dict = torch.load(output_path, weights_only=True, map_location=device)    
        if dict_name in pretrained_dict:
            pretrained_dict = pretrained_dict[dict_name]
        print('load checkpoint')
        return pretrained_dict
    else:
        return None

def csv_simple(loss_past, csv_name=None):
    global pt_key, csv_output_pic_filenumber
    if csv_name is not None:
        tag = csv_name
    else: 
        tag = 'train'
       #if csv_output_pic_filenumber > 0:
    csv_output_path = os.path.join(home_dir, LOCAL_FILE_STORE, 'pic', csv_output_pic_folder , 'csv_' +  pt_key + '_' + tag + '.csv')
    csv_output_path = csv_output_path + '.' + str(csv_output_pic_filenumber + 1) + '.csv'
    with open(csv_output_path , 'w') as w:
        for i in loss_past:
            w.write(str(i) + ',')
    print('save some csv train data', csv_output_path)

def make_load_checkpoint_name(chkpt):
    i = glob.glob(chkpt + '*')
    i.sort()
    if len(i) > 0:
        output_path_local = i[-1] 
    else:
        output_path_local = chkpt
    output_path_filenumber = len(i)
    if output_path_filenumber > 0:
        xstring = '0000000000'
        ystring = (xstring + str(highest_number(output_path_local)))[-5:]
        output_path_local = output_path + '.' + str( ystring ) # + str(output_path_filenumber)
    return output_path_local 

    pass

def print_in_columns( data):
    if not data:
        return
    data = [str(item) for item in data]
    try:
        terminal_width = shutil.get_terminal_size().columns
    except OSError:
        terminal_width = 80
    max_len = max(len(item) for item in data)
    num_items = len(data)
    column_width = max_len + 2
    num_cols = terminal_width // column_width
    if num_cols == 0:
        num_cols = 1
        column_width = terminal_width
    num_rows = math.ceil(num_items / num_cols)
    for row in range(num_rows):
        for col in range(num_cols):
            index = col * num_rows + row
            if index < num_items:
                d = str(data[index]) + '                    '
                d = d[: column_width]
                print(d, end="")
        print() # Newline at the end of each row
