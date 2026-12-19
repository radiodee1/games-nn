#!/usr/bin/env python3

from .default import DefaultLLM
from .remote import Oai
import sys 

class Ollama (DefaultLLM):

    def __init__(self, model, streaming=False, chat=True, visual=True, think=False, key=None) -> None:
        super().__init__(model, streaming, chat, visual, think, key)
        pass 

class OllamaImages (Oai): ## Oai

    def __init__(self, model, streaming=False, chat=True, visual=True, think=False, key=None) -> None:
        super().__init__(model, streaming, chat, visual, think, key)
        self.url = 'http://localhost:11434/v1/'
        self.url_ending_chat = 'chat/completions'
        self.image_token_budget = None 
        
        pass 

    def payload(self, image=None, context=None, text=None):
        x = super().payload(image, context, text)
        if self.image_token_budget != None:
            self.data["options"] = { 
                "image_token_budget": self.image_token_budget
            }
            
        #print('images', len(self.images))
        print(self.data)
        return x

class Vjepa2Demo (DefaultLLM):
    def __init__(self, model, streaming=False, chat=True, visual=True, think=False, key=None) -> None:
        super().__init__(model, streaming, chat, visual, think, key)
        self.write_to_text = False  ## skip json output
        self.write_json_directory = 'workspace/VJEPA2_FILES/demo'
        import notebooks.vjepa2_demo_cpu as vjepa2
        self.vjepa2_demo = vjepa2
        pass 

    def do(self, image=None, context=None, text=None):
        #import notebooks.vjepa2_demo_cpu as vjepa2 
        #from notebooks.vjepa2_demo_cpu import run_sample_inference
        self.vjepa2_demo.foldername = self.foldername
        self.vjepa2_demo.lora = self.lora
        self.vjepa2_demo.key = self.key
        self.vjepa2_demo.image_span = 1 
        self.vjepa2_demo.args_frames = self.video 
        self.vjepa2_demo.bootstrap_vjepa_imports(self.vjepa2_demo.resolve_vjepa_root('~/workspace/vjepa2'))

        x = self.vjepa2_demo.run_sample_inference(self.key)
        return x 

class Vjepa2MT (DefaultLLM):
    def __init__(self, model, streaming=False, chat=True, visual=True, think=False, key=None) -> None:
        super().__init__(model, streaming, chat, visual, think, key)
        self.write_to_text = False  ## skip json output
        self.write_json_directory = 'workspace/VJEPA2_FILES/demo'
        self.result = ''
        print('Vjepa2MT')
        pass 

    def do(self, image=None, context=None, text=None):
        x = self.pygame_mechanical()

        #print(x , 'get_single_key here')
        return x 


    def pygame_mechanical(self):
        import pygame 
        pygame.init()
        #print(self.inverse_size, 'inverse_size')
        screen = pygame.display.set_mode((320 / (self.inverse_size / 2), 420 / (self.inverse_size / 2)))
        pygame.display.set_caption("Escape Key to quit.")
        try:
            image = pygame.image.load("./pic/figure_0.png")
        except pygame.error:
            image = pygame.Surface((320 / (self.inverse_size / 2), 420 / (self.inverse_size / 2 )))
            image.fill((200, 50, 50))

        screen.fill((255, 255, 255))  # White background
        screen.blit(image, (0, 0))  # Position x, y
        pygame.display.flip()

        waiting = True
        while waiting:
            event = pygame.event.wait()  # Pauses CPU until an event happens
            if event.type == pygame.QUIT:
                waiting = False
            elif event.type == pygame.KEYDOWN:
                key_name = pygame.key.name(event.key)

                if key_name == 'esc':
                    print('esc')
                if key_name == 'up':
                    return 'right.move.up'
                if key_name == 'down':
                    return 'right.move.down'
                if key_name == 'space':
                    return 'wait'
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                print(key_name)
                waiting = False  # Exit loop on any key press
                return 'wait'


        pygame.quit()
        sys.exit()

class Vjepa2RAM (DefaultLLM):
    def __init__(self, model, streaming=False, chat=True, visual=True, think=False, key=None) -> None:
        super().__init__(model, streaming, chat, visual, think, key)
        self.write_to_text = False  ## skip json output
        self.write_json_directory = 'workspace/VJEPA2_FILES/demo'
        self.result = '' 
        self.last_ball_y = 0
        print('Vjepa2RAM')
        pass 

    def do(self, image=None, context=None, text=None):
        #x = self.pygame_mechanical()
        x = 'wait'
        if len(self.ram_value) > 0:
            print('ram_value exists')
            if 'ball_y' in self.ram_value and 'paddle_y' in self.ram_value:
                print('keys exist')
                if self.ram_value['ball_y'] == 0:
                    return x 
                if self.ram_value['ball_y'] > self.ram_value['paddle_y'] + 0 : #and self.last_ball_y - self.ram_value['ball_y'] <= 0:
                    print('move down')
                    x = 'right.move.down'
                elif self.ram_value['ball_y'] < self.ram_value['paddle_y'] - 0: # and self.last_ball_y - self.ram_value['ball_y'] >= 0:
                    print('move up')
                    x = 'right.move.up'
                self.last_ball_y = self.ram_value['ball_y']
        #input(">") 
        return x 

    def set_ram_value(self, rv):
        self.ram_value = rv 

