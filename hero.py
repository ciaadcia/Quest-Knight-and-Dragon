from random import randint
class Hero():
    def __init__(self, name, health, armor, power):
       self.name = name
       self.health = health
       self.armor = armor
       self.power = power
       self.new = True
    def print_info(self):
       print('Tingkat kesehatan:', self.health)
       print('Kelas armor:', self.armor)
    def check_alive(self):
        if self.health > 0:
            return True
        else:
            return False
    def strike(self, enemy):
       enemy.armor -= self.power
       if enemy.armor < 0:
           enemy.health += enemy.armor
           enemy.armor = 0
class Warrior(Hero):
    def hello(self):
        if self.new:
            print('-> PAHLAWAN BARU! Seorang prajurit yang terampil muncul dari kedalaman hutan', self.name )
            self.new = False
        else:
            print('Bela diri', self.name, 'muncul lagi') 
    def attack(self, enemy):
        print(self.name , 'tanpa rasa takut menerkam', enemy.name )
        print('Hasil pertarungan untuk', self.name )
        self.print_info()
        print('Hasil pertarungan untuk', enemy.name )
        enemy.print_info()
class Dragon(Hero):
    def hello(self):
        if self.new:
            print('-> PAHLAWAN BARU! Naga ganas', self.name, ' turun dari langit')
            self.new = False
        else:
            print('Sekali lagi naga yang marah', self.name, 'muncul di hadapan kita')
    def attack(self, enemy):
        print(self.name , 'mengarahkan aliran api yang mematikan ke', enemy.name )
        print('Hasil pertarungan untuk', self.name )
        self.print_info()
        print('Hasil pertarungan untuk', enemy.name )
        enemy.print_info()
knight = Warrior('Richard', 50, 25, 20)
print('Salam kepada Anda, ksatria yang baik', knight.name )
print('Anda berdiri di pintu masuk ke hutan yang penuh dengan bahaya mematikan. Apakah Anda siap untuk pergi ke sana dan melawan musuh (ya/tidak)?')
answer = input()
if answer == 'ya':
    play = True
    print('\n***Biarkan pertarungan dimulai!*** \n')
else:
    play = False
enemies = list()
enemies.append(Warrior('Peter', 15, 0, 10))
enemies.append(Warrior('Sergio', 10, 15, 5))
enemies.append(Dragon('Drogon', 1, 25, 60))
enemies.append(Dragon('Viserion', 1, 10, 30))
while play:
    enemy = enemies[randint(0,len(enemies)-1)]
    enemy.hello()
    enemy.print_info()
    is_attack = input('Bergabunglah dalam pertarungan (ya / tidak)?')
    if is_attack == 'ya':
        if randint(0,1) == 1:
            fighters = [knight, enemy]
        else:
            fighters = [enemy, knight]
        fighters [0].strike(fighters[1])
        fighters [0].attack(fighters[1])
    print('---')
    if enemy.check_alive() == False:
        print(enemy.name , 'meninggal karena serangan', knight.name, '\n')
        enemies.remove(enemy)
    if knight.check_alive() == False:
        print('Ksatria pemberani', knight.name , 'tewas dalam pertempuran dengan musuh')
        play = False
    if len(enemies) == 0:
        print('Ksatria pemberani', knight.name , 'mengalahkan semua musuh!')
        play = False
print('Itulah akhir dari dongeng')
