

from .default import DefaultPlugin


class LunarLanderAgent( DefaultPlugin ):

    def __init__(self, mode="rgb_array", inverse_size=4, show_image=True) -> None:
        super().__init__(mode, inverse_size, show_image)
        self.agent = 'LunarLander-v3'
        self.prompt_string = "LunarLander! Land the spacecraft on the spot between the flags."
        self.meaning = ['NOOP', 'GO_LEFT', 'MAIN_ENGINE', 'GO_RIGHT']

    def read_actions(self):
        ## no description available??
        self.no_description()
        print(self.action_meaning)

    def start_sequence(self):
        self.action = 0 
        for i in range(5 // self.frame_skip ):
            self.draw()
        return super().start_sequence()

class PongAgent( DefaultPlugin ):

    def __init__(self, mode="rgb_array", inverse_size=4, show_image=True) -> None:
        super().__init__(mode, inverse_size, show_image)
        self.agent = 'PongNoFrameskip-v4'
        #self.agent = 'Pong-v4'
        self.action = 0
        self.prompt_string = (
                "Pong! Return the ball to the oponent and score to win the game."
                " You are the right paddle. Your paddle is green. Ignore the SCORE at the top of the screen."
                # " Calculate the change in x and the change in y to predict where the ball is going."
                " Notice the y position of the ball."
                " If the ball is higher than you, move up. If the ball is lower than you, move down."
                " If the paddle is lined up to hit the ball, wait."
                " Show some of your thinking process and then give your final answer."
        )
        #self.prompt_string = "Describe the contents of this picture."
        self.meaning = [ 'control.move.wait', 'control.move.serve', 'control.move.up', 'control.move.down', None, None ]
        self.index = {
            'ball_x': 49,
            'ball_y': 54,
            'paddle_x': 46,
            'paddle_y': 51, #21,
            'enemy_x': 45,
            'enemy_y': 50,
            'right_score': 14,
            'left_score': 13 
        }
        # 8, 21, 49, 50, 51

    def start_sequence(self):
        self.action = 0
        if self.frame_skip == None:
            frame_skip = 1
        else:
            frame_skip = self.frame_skip
        for i in range(58 // frame_skip ):
            self.draw()
        return super().start_sequence()

    def draw(self, surface=None):
        x = super().draw(surface)
        if self.reward > 0:
            self.r_score += int(abs(self.reward))
        if self.reward < 0:
            self.l_score += int(abs(self.reward))

        if self.ram:
            #print(self.observation[0])
            print(self.observation[self.index['ball_x']], 'ball_x', self.index['ball_x'])
            print(self.observation[self.index['ball_y']], 'ball_y', self.index['ball_y'])
            #print(self.observation[self.index['ball_m']], 'ball_m', self.index['ball_m'])
            print(self.observation[self.index['paddle_y']], 'paddle_y', self.index['paddle_y'])
            #print(self.observation[self.index['input']], 'input')
            #print(self.observation[8], 'mystery1', 8)
            #print(self.observation[21], 'mystery2', 21)
            #print(self.observation[51], 'mystery3', 51)
            for i in self.index:
                self.ram_value[i] = int (self.observation[ self.index[i]])
            print(self.ram_value)
        return x 

    def image_save(self, f):
        if len(self.ram_value) > 0 and 'ball_x' in self.ram_value and self.ram_value['ball_x'] < 128:
            return False
        x = super().image_save(f)

class BreakoutAgent( DefaultPlugin ):

    def __init__(self, mode="rgb_array", inverse_size=4, show_image=True) -> None:
        super().__init__(mode, inverse_size, show_image)
        self.agent = 'BreakoutNoFrameskip-v4'
        #self.agent = ''
        self.action = 0
        self.prompt_string = (
                "Breakout! Return the ball and break down the wall to win the game."
                " You are on the bottom of the screen. Hit the ball to break up the wall and gain points."
                " You can move your paddle to the right or left. You can only do one action at a time."
                " Show some of your thinking process and then give your final answer."
        )
        self.meaning = [ 'control.move.wait', 'control.move.serve', 'control.move.right', 'control.move.left' ]


    def draw(self, surface=None):
        x = super().draw(surface)
        if self.reward > 0:
            self.r_score += int(abs(self.reward))
        if self.reward < 0:
            self.l_score += int(abs(self.reward))
        return x 

class PongVjepa2Agent (PongAgent):

    def __init__(self, mode="rgb_array", inverse_size=4, show_image=True) -> None:
        super().__init__(mode, inverse_size, show_image)
        self.meaning = [ 'wait', None, 'right.move.up', 'right.move.down' , None, None]
        self.agent ='PongNoFrameskip-v4' 
        self.prompt_string = ''
        self.frame_skip = 1 

    def scrape(self, txt, replace=False):
        self.action_string = ''
        self.action = None
        return super().scrape(txt, replace)
