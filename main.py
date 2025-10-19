import pygame as pg
import pygame.locals as pgl 

def main():
    pg.init()
    running = True
    screen = pg.display.set_mode((800, 800))
    pg.display.set_caption('Kens Asteroids')
    pg.display.update()


    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
                pg.quit()
        screen.fill('black')
        pg.display.flip()


if __name__=='__main__':
    main()



# SCREEN_WIDTH = 800
# SCREEN_HEIGHT = 600

# def main():
#     print("Starting Asteroids!")


#     pygame.init()
#     pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
#     Run = True
#     while True:
#         screen.fill('black')
#         screen.flip()
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 return
          


# if __name__ == "__main__":
#     main()
