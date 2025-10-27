import random
from colorama import Fore, Style

class Program():
    def __init__(self):
        self.colors = {
            'blue': Fore.BLUE,
            'white': Fore.WHITE,
            'grey': Fore.LIGHTBLACK_EX,
            'yellow': Fore.YELLOW,
            'red': Fore.RED,
            'orange': Fore.LIGHTRED_EX,
            'pink': Fore.MAGENTA,
            'purple': Fore.LIGHTMAGENTA_EX,
            'green': Fore.GREEN
        }

        self.color_list = [random.choice(list(self.colors.keys())) for _ in range(4)]
    
    def start(self):
        print(self.color_list)
        print('''
        ** Welcome to Game! BY ALI **   
        ''')
        print("Colors:")
        for name, color in self.colors.items():
            print(f"{color}{name}{Style.RESET_ALL}")
        print()
        print('Enter your colors(Example: Green Green Red White): ')
        while True:
            user = input('').split()
            score = []

            for i in range(len(user)):
                if user[i] == self.color_list[i]:
                    print(f'{self.colors['green']}Correct{Style.RESET_ALL}')
                    score.insert(i,user[i])
                elif user[i] in self.color_list:
                    print(f'{self.colors['yellow']}Correct color but wrong position{Style.RESET_ALL}')
                else:
                    print(f'{self.colors['red']}Wrong{Style.RESET_ALL}')

            if score == self.color_list:
                print(f'{self.colors['green']}You Win!{Style.RESET_ALL}')
                break



program = Program()

program.start()
