import pygame,random,sys

CELL_SIZE=20
CELL_NUMBER=30
class Snake:
    def __init__(self):
        self.body=[(5,5),(4,5),(3,5)]
        self.direction=(1,0)
        self.add_segment=False

    def draw(self,screen):
        for index,i in enumerate(self.body):
            if index==0:
                pygame.draw.rect(screen,(0,255,0),
                                             (i[0]*CELL_SIZE,i[1]*CELL_SIZE,
                                              CELL_SIZE,CELL_SIZE))
            else: 
                pygame.draw.rect(screen,(0,228,0),
                                             (i[0]*CELL_SIZE,i[1]*CELL_SIZE,
                                              CELL_SIZE,CELL_SIZE))


    def move(self):
        headsnake=self.body[0]
        head_x=headsnake[0]
        head_y=headsnake[1]
        new_head_x=head_x+self.direction[0]
        new_head_y=head_y+self.direction[1]
        self.body.insert(0,(new_head_x,new_head_y))
        if self.add_segment:
            self.add_segment = False 
        else:
            self.body.pop()


class Food:
    def __init__(self):
        self.randomize()

    def randomize(self):
        x=random.randint(0,CELL_NUMBER-1)
        y=random.randint(0,CELL_NUMBER-1)
        self.pos=(x,y)

    def draw(self, screen):
        pos_x=self.pos[0]*CELL_SIZE
        pos_y=self.pos[1]*CELL_SIZE

        food_rect=pygame.Rect(pos_x,pos_y,CELL_SIZE,CELL_SIZE)

        pygame.draw.circle(screen,(255,0,0),food_rect.center,CELL_SIZE//2)


class Game:
    def __init__(self):
        pygame.init()
        self.screen=pygame.display.set_mode((CELL_NUMBER * CELL_SIZE, CELL_NUMBER * CELL_SIZE))
        self.snake=Snake()
        self.food=Food()
        self.clock=pygame.time.Clock()
        self.font=pygame.font.SysFont("arial",30)
        self.is_game_over = False

    def update(self):
        self.snake.move()
        if self.snake.body[0]==self.food.pos:
            self.food.randomize()
            self.snake.add_segment=True
        if self.snake.body[0] in self.snake.body[1:] or (self.snake.body[0][0]<0 or self.snake.body[0][0]>=CELL_NUMBER) or (self.snake.body[0][1]<0 or self.snake.body[0][1]>=CELL_NUMBER):
            self.is_game_over=True

    def gameover(self):
        if self.is_game_over==True:
            score_surface = self.font.render(f"GAME OVER: {len(self.snake.body) - 3}", True, (255, 0, 0))
            retry_surface = self.font.render("Appuyez sur ENTREE pour recommencer", True, (255, 0, 0))
            self.screen.blit(score_surface, (10, 10))
            self.screen.blit(retry_surface, (10, 50))
        else:
            texte_surface=self.font.render("Score: "+str(len(self.snake.body)),True,(0,255,0))
            self.screen.blit(texte_surface,(10,10))

    def run(self):
        running=True
        while running:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    running=False
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_UP and self.snake.direction != (0,1):
                        self.snake.direction=(0,-1)
                    if event.key==pygame.K_DOWN and self.snake.direction !=(0,-1):
                        self.snake.direction=(0,1)
                    if event.key==pygame.K_LEFT and self.snake.direction!=(1,0):
                        self.snake.direction=(-1,0)
                    if event.key==pygame.K_RIGHT and self.snake.direction !=(-1,0):
                        self.snake.direction=(1,0)
                    if event.key == pygame.K_RETURN and self.is_game_over:
                        self.reset_game()
            if not self.is_game_over:
                self.update()
            self.draw()
            self.clock.tick(10)
        pygame.quit()

    def reset_game(self):
        self.snake=Snake()
        self.food.randomize()
        self.is_game_over=False

    def draw(self):
        self.screen.fill((0,0,0))
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        self.gameover()
        pygame.display.flip()

if __name__ == "__main__":
    game=Game()
    game.run()