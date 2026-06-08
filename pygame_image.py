import os
import sys
import pygame as pg

os.chdir(os.path.dirname(os.path.abspath(__file__)))

WIDTH, HEIGHT = 1600, 900


def main():
    pg.display.set_caption("はばたけ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    clock = pg.time.Clock()
    bg_img = pg.image.load("fig/pg_bg.jpg")
    bg_img2 = pg.transform.flip(bg_img, True, False)
    img0 = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    img = pg.transform.flip(img0, True, False)
    bird_rct = img.get_rect()
    bird_rct.center = 900, 400
    scroll = 0
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return
        key_lst = pg.key.get_pressed()
        scroll -= 5
        if scroll <= -WIDTH:
            scroll = 0
        screen.blit(bg_img, [scroll, 0])
        screen.blit(bg_img2, [scroll + WIDTH, 0])
        if key_lst[pg.K_UP]:
            bird_rct.move_ip(0, -5)
        if key_lst[pg.K_DOWN]:
            bird_rct.move_ip(0, +5)
        if key_lst[pg.K_LEFT]:
            bird_rct.move_ip(-5, 0)
        if key_lst[pg.K_RIGHT]:
            bird_rct.move_ip(+5, 0)
        screen.blit(img, bird_rct)
        pg.display.update()
        tmr += 1
        clock.tick(200)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
