"""EP1 sound: phonk drops on the piano, on Fortune's landing and on the vending machine; music stops for "Please don't", TAILS and the ten-feet stop"""
import sys; sys.path.insert(0, '../lib')
from mixer import mix
import tl
A, B = tl.HIT1, tl.HIT2
BIG = lambda t, g=-5: [('impact/1687_dramatic_metal_explosion_impact.wav', t, g, 0, 1.1, 'afade=t=out:st=0.35:d=0.7'), ('hit/2980_factory_metal_hard_hit.wav', t, g-2, 0, 1.4)]
SFX = [('cartoon/395_cartoon_falling_whistle.wav', A-1.95, -15, 0, 1.95), *BIG(A, -7), ('cartoon/473_cartoon_failure_piano.wav', A+.02, -6, 0, .75), ('wood/3136_wood_plank_dominoes_fall.wav', A+.15, -15, 0, .9), ('cartoon/2895_metallic_boing_hit.wav', 3.87, -12, 0, .9),
 ('impact/1279_fast_thunder_impact.wav', 5.93, -12, 0, 1.5), ('swoosh/166_fast_small_sweep_transition.wav', 7.4, -15, 0, 1), ('swoosh/166_fast_small_sweep_transition.wav', 7.93, -15, 0, 1), ('cartoon/2364_hard_pop_click.wav', 7.28, -20, 0, .3),
 ('hit/2167_short_slap_or_clap.wav', 9.57, -8, 0, .5), ('sweep/165_sweeping_the_sidewalk.wav', 10.0, -14, 0, 1.0), ('swoosh/1464_quick_swoosh_accent.wav', 11.12, -16, 0, .6),
 *[('sweep/165_sweeping_the_sidewalk.wav', t, -23, 2, .4) for t in (13.66, 14.18, 14.64)], ('cartoon/527_cartoon_sad_party_horn.wav', 15.42, -15, 0, .9),
 ('swoosh/1484_speeding_swoosh.wav', 15.9, -14, 0, 1.0), ('impact/1686_underground_explosion_impact_echo.wav', 16.85, -7, 0, 2.2), ('impact/1279_fast_thunder_impact.wav', 18.38, -12, 0, 1.2),
 *[('hit/2151_soft_quick_punch.wav', 19.42+i*.179, -18, 0, .2) for i in range(7)], ('cartoon/2363_game_blood_pop_slide.wav', 20.96, -8, 0, .5), ('cartoon/2888_funny_video_game_slide.wav', 21.1, -13, 0, .7), ('hit/2498_body_impact_falling_into_the_sand.wav', 21.85, -6, 0, .8), ('cartoon/746_cartoon_dazzle_hit_and_birds.wav', 21.88, -13, 0, 1.1),
 ('funny/2358_long_pop.wav', 22.58, -8, 0, .5), ('cartoon/2889_funny_cartoon_fast_splat.wav', 22.96, -7, 0, .6), ('animals/27_tropical_bird_squeak.wav', 23.36, -14, 0, .5),
 ('coin/3183_fluttering_coin.wav', 24.95, -12, 0, 1.1), ('coin/3217_game_coin_touch.wav', 26.2, -13, 0, .5), ('impact/772_quick_zoom_impact.wav', 26.88, -16, 0, .8), ('animals/27_tropical_bird_squeak.wav', 28.75, -20, 0, .4), ('hit/2498_body_impact_falling_into_the_sand.wav', 29.82, -12, 0, .6), ('swoosh/1464_quick_swoosh_accent.wav', 31.32, -17, 0, .6),
 ('swoosh/1461_short_wind_swoosh.wav', 34.98, -14, 0, .5), ('hit/2151_soft_quick_punch.wav', 35.18, -8, 0, .4), ('boom/490_human_single_heart_beat.wav', 36.35, -9, 0, 1), ('boom/490_human_single_heart_beat.wav', 37.45, -9, 0, 1),
 ('coin/3183_fluttering_coin.wav', 38.96, -13, 0, 1.3), ('coin/3217_game_coin_touch.wav', 40.38, -10, 0, .5), ('cinematic/498_deep_heartbeat_impact.wav', 40.4, -7, 0, 2),
 ('swoosh/1461_short_wind_swoosh.wav', 42.66, -16, 0, .5), ('swoosh/166_fast_small_sweep_transition.wav', 43.4, -16, 0, .8), ('cartoon/395_cartoon_falling_whistle.wav', B-1.1, -19, .85, 1.1), ('gasp/966_male_astonished_gasp.wav', 44.06, -12, 0, .5), *BIG(B, -3), ('sweep/172_sweeping_glass_debris.wav', B+.15, -14, 0, 1.4),
 ('applause/518_small_group_cheer_and_applause.wav', 45.6, -23, .2, 1.9), *[('hit/2151_soft_quick_punch.wav', 45.6+i*.2, -20, 0, .2) for i in range(9)], ('sweep/165_sweeping_the_sidewalk.wav', 47.36, -6, 2, .42), ('hit/2498_body_impact_falling_into_the_sand.wav', 50.18, -8, 0, .7), ('hit/2151_soft_quick_punch.wav', 50.93, -13, 0, .4),
 ('cartoon/395_cartoon_falling_whistle.wav', 53.3, -12, .3, 1.22), ('impact/1687_dramatic_metal_explosion_impact.wav', 54.52, -8, 0, .65, 'lowpass=f=420')]
D = 14.775  # the drop inside the track (130 BPM, bar = 1.846 s); cowbell intro before it
UNDER = 'lowpass=f=700'  # muffled, "next room" beat
MUSIC = [(D-A, D, 0, 2), (D, D+8.55-A, A, -5), (D-(16.85-8.55), D, 8.55, -1), (D, D+6.9, 16.85, -5), (D+6.9, D+10.03, 23.75, -4, UNDER), (D+10.03, D+15.7, 26.88, -5),
         (D-8.3, D-8.3+4.3, 36.0, -1), (D-2.25, D, B-2.25, -3), (D+14.77, D+15.67, B, -3), (D+15.67, D+17.67, 45.5, -8), (D-8.3, D-8.3+5.25, 49.25, 1)]
mix(tl.SEG, SFX, MUSIC, '../lib/music_phonk_entrance.wav', tl.DUR, 'mix.wav')
