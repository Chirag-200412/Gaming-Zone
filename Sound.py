import pygame as pg


class Sound(object):
    def __init__(self):
        self.sounds = {}
        self.load_sounds()

    def load_sounds(self):
        self.sounds['overworld'] = pg.mixer.Sound('soundsformario/overworld.wav')
        self.sounds['overworld_fast'] = pg.mixer.Sound('soundsformario/overworld-fast.wav')
        self.sounds['level_end'] = pg.mixer.Sound('soundsformario/levelend.wav')
        self.sounds['coin'] = pg.mixer.Sound('soundsformario/coin.wav')
        self.sounds['small_mario_jump'] = pg.mixer.Sound('soundsformario/jump.wav')
        self.sounds['big_mario_jump'] = pg.mixer.Sound('soundsformario/jumpbig.wav')
        self.sounds['brick_break'] = pg.mixer.Sound('soundsformario/blockbreak.wav')
        self.sounds['block_hit'] = pg.mixer.Sound('soundsformario/blockhit.wav')
        self.sounds['mushroom_appear'] = pg.mixer.Sound('soundsformario/mushroomappear.wav')
        self.sounds['mushroom_eat'] = pg.mixer.Sound('soundsformario/mushroomeat.wav')
        self.sounds['death'] = pg.mixer.Sound('soundsformario/death.wav')
        self.sounds['pipe'] = pg.mixer.Sound('soundsformario/pipe.wav')
        self.sounds['kill_mob'] = pg.mixer.Sound('soundsformario/kill_mob.wav')
        self.sounds['game_over'] = pg.mixer.Sound('soundsformario/gameover.wav')
        self.sounds['scorering'] = pg.mixer.Sound('soundsformario/scorering.wav')
        self.sounds['fireball'] = pg.mixer.Sound('soundsformario/fireball.wav')
        self.sounds['shot'] = pg.mixer.Sound('soundsformario/shot.wav')

    def play(self, name, loops, volume):
        self.sounds[name].play(loops=loops)
        self.sounds[name].set_volume(volume)

    def stop(self, name):
        self.sounds[name].stop()

    def start_fast_music(self, core):
        if core.get_map().get_name() == '1-1':
            self.stop('overworld')
            self.play('overworld_fast', 99999, 0.5)
