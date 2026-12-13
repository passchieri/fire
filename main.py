from dataclasses import dataclass

import pygame
import sys
import numpy as np
from pygame import Event
import numpy as np

@dataclass(frozen=True)
class Config:
    WIDTH = 800
    HEIGHT = 800
    BSIZE = 5
    XSIZE = WIDTH // BSIZE
    YSIZE = HEIGHT // BSIZE
    FPS = 20

@dataclass
class ControlParameters:
    wind=-1
    x_random=1
    y_random=1
    color_decay=12



def make_fire_palette():
    palette = np.zeros((256, 3), dtype=np.uint8)

    # Segment sizes (you can tweak these)
    s1 = 64   # white → yellow
    s2 = 64   # yellow → orange
    s3 = 64   # orange → red
    s4 = 64   # red → black

    # 1. White → Yellow (255,255,255) → (255,255,0)
    for i in range(s1):
        t = i / (s1 - 1)
        palette[255-i] = [
            255,
            255,
            int(255 * (1 - t))
        ]

    # 2. Yellow → Orange (255,255,0) → (255,128,0)
    for i in range(s2):
        t = i / (s2 - 1)
        palette[255-s1 - i] = [
            255,
            int(255 - t * (255 - 128)),
            0
        ]

    # 3. Orange → Red (255,128,0) → (255,0,0)
    for i in range(s3):
        t = i / (s3 - 1)
        palette[255-s1 - s2 - i] = [
            255,
            int(128 * (1 - t)),
            0
        ]

    # 4. Red → Black (255,0,0) → (0,0,0)
    for i in range(s4):
        t = i / (s4 - 1)
        palette[255-s1 - s2 - s3 - i] = [
            int(255 * (1 - t)),
            0,
            0
        ]
    return palette

def handle_events(event:Event,tracking:bool, cp:ControlParameters)->bool:

    if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
        pygame.quit()
        sys.exit()
    if event.type == pygame.MOUSEBUTTONDOWN:
        tracking = True
    if event.type == pygame.MOUSEBUTTONUP:
        tracking = False
    if event.type == pygame.KEYDOWN:
        if event.key==pygame.K_UP and cp.y_random<5:
            cp.y_random=cp.y_random+1
        if event.key==pygame.K_DOWN and cp.y_random>0:
            cp.y_random=cp.y_random-1
        if event.key==pygame.K_RIGHT and cp.x_random<5:
            cp.x_random=cp.x_random+1
        if event.key==pygame.K_LEFT and cp.x_random>0:
            cp.x_random=cp.x_random-1
    if tracking and event.type == pygame.MOUSEMOTION:
        if event.rel[0]<-4 and cp.wind<5:
            cp.wind=cp.wind+1
        if event.rel[0]>4 and cp.wind>-5:
            cp.wind=cp.wind-1

        if event.rel[1]>4 and cp.color_decay<100:
            cp.color_decay=cp.color_decay+1
        if event.rel[1]<-4 and cp.color_decay>0:
            cp.color_decay=cp.color_decay-1

    return tracking

def ignite(blocks: np.ndarray, conf: Config) -> np.ndarray:
    # size=40
    blocks[:, -1] = np.random.randint(64, 256, size=(conf.XSIZE), dtype=np.uint8)
    # blocks[conf.XSIZE//2-size//2:conf.XSIZE//2+size//2, conf.YSIZE-size:conf.YSIZE] = 255  # Add a bright spot in the middle
    return blocks
    # new_blocks[conf.XSIZE//2-5:conf.XSIZE//2+5, conf.YSIZE-10:conf.YSIZE] = 255  # Add a bright spot in the middle


def init(conf: Config)-> np.ndarray:
    # blocks = np.random.randint(0, 256, size=(XSIZE, YSIZE, 3), dtype=np.uint8)
    blocks = np.zeros((conf.XSIZE, conf.YSIZE), dtype=np.uint8)
    blocks=ignite(blocks, conf)
    # blocks[:, -1] = np.random.randint(192, 256, size=(conf.XSIZE), dtype=np.uint8)
    return blocks


def step(blocks: np.ndarray, cp: ControlParameters, conf: Config) -> np.ndarray:
    new_blocks = np.copy(blocks)
    for y in range(0,conf.YSIZE-1):
        color_decay=np.random.randint(0,cp.color_decay+1, size=(conf.XSIZE), dtype=np.uint8)
        x_offset = np.random.randint(cp.wind-cp.x_random, cp.wind+cp.x_random+1, size=(conf.XSIZE), dtype=np.int8)
        y_offset = np.random.randint(1, 2+cp.y_random, size=(conf.XSIZE), dtype=np.int8)
        for x in range(conf.XSIZE):
            xn=x-int(x_offset[x])
            if xn<0:xn=xn+conf.XSIZE
            if xn>=conf.XSIZE:xn=xn-conf.XSIZE
            yo=y+int(y_offset[x])
            if yo>=conf.YSIZE:yo=conf.YSIZE-1
            new_color = int(blocks[x, yo]) - int(color_decay[x])
            if new_color < 0:
                new_color = 0
            new_blocks[xn, y] = new_color
    ignite(new_blocks, conf)
    return new_blocks

def main():
    conf:Config= Config()
    cp:ControlParameters= ControlParameters()

    pygame.init()
    screen = pygame.display.set_mode((conf.WIDTH, conf.HEIGHT))
    clock = pygame.time.Clock()

    blocks = init(conf)
    palette = make_fire_palette()
    tracking = False
    surf = pygame.Surface((conf.BSIZE, conf.BSIZE), pygame.SRCALPHA)

    while True:
        # --- Event handling ---
        for event in pygame.event.get():
            tracking = handle_events(event, tracking,cp)

        # --- Drawing ---
        blocks = step(blocks, cp, conf)
        screen.fill((0,0,0))  # dark background
        for x in range(conf.XSIZE):
            for y in range(conf.YSIZE):
                color = int(blocks[x, y])
                # if color<0:color=0
                if color>255:color=255
                if color>0:
                    pygame.draw.rect(screen, palette[color], (x * conf.BSIZE, y * conf.BSIZE, conf.BSIZE, conf.BSIZE))
                # pygame.draw.circle(screen, palette[color], (x * conf.BSIZE, y * conf.BSIZE), conf.BSIZE// 2)
                # pygame.draw.circle(surf, palette[color], (conf.BSIZE//2, conf.BSIZE//2), conf.BSIZE//2)  # 128 = half transparent
                    screen.blit(surf, (x * conf.BSIZE, y * conf.BSIZE),special_flags=pygame.BLEND_RGBA_ADD)


        font = pygame.font.SysFont("Arial", 24)
        text_surface = font.render(f"WIND: {cp.wind}  COLOR_DECAY: {cp.color_decay}  XRANDOM: {cp.x_random}  YRANDOM: {cp.y_random}", True, (255, 255, 255))
        screen.blit(text_surface, (10, 10))
        # --- Update ---
        pygame.display.flip()
        clock.tick(conf.FPS)


if __name__ == "__main__":
    main()
