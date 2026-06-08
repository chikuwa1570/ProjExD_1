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
    imgs = {
        (+5, 0): img,
        (+5, -5): pg.transform.rotozoom(img, 45, 0.9),
        (0, -5): pg.transform.rotozoom(img, 90, 0.9),
        (-5, -5): pg.transform.rotozoom(img0, -45, 0.9),
        (-5, 0): img0,
        (-5, +5): pg.transform.rotozoom(img0, 45, 0.9),
        (0, +5): pg.transform.rotozoom(img, -90, 0.9),
        (+5, +5): pg.transform.rotozoom(img, -45, 0.9),
    }
    bird_img = imgs[(-5, 0)]
    bird_rct = bird_img.get_rect()
    bird_rct.center = 900, 400
    delta = {
        pg.K_UP: (0, -5),
        pg.K_DOWN: (0, +5),
        pg.K_LEFT: (-5, 0),
        pg.K_RIGHT: (+5, 0),
    }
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
        sum_mv = [-5, 0]
        for k, mv in delta.items():
            if key_lst[k]:
                sum_mv[0] += mv[0]
                sum_mv[1] += mv[1]
        bird_rct.move_ip(sum_mv)
        if bird_rct.left < 0 or WIDTH < bird_rct.right or bird_rct.top < 0 or HEIGHT < bird_rct.bottom:
            bird_rct.move_ip(-sum_mv[0], -sum_mv[1])
        mv_tuple = tuple(sum_mv)
        if mv_tuple in imgs:
            bird_img = imgs[mv_tuple]
        screen.blit(bird_img, bird_rct)
        pg.display.update()
        tmr += 1
        clock.tick(200)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
