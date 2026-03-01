#     # $ slider_SM = SpriteManager(update = slider_update)
#     # $ slider_x = 0
#     # $ slider_direction = "right"
#     # $ slider_bar_width = int(545 / 2)
#     # show screen game_bar
 
#     # # Bar size
#     # $ slider_bar_size = (int(545 / 2), int(70 / 2))

#     # # --- SAFE ZONE ---
#     # $ safe_zone_image = Image("safe-zone.png")
#     # $ safe_zone_transform = Transform(child=safe_zone_image, zoom=0.5)
#     # $ safe_zone_size = (int(149 / 2), int(70 / 2))

#     # $ slider_sprites = []
#     # $ slider_sprites.append(slider_SM.create(safe_zone_transform))
#     # $ slider_sprites[-1].type = "safe-zone"
#     # $ slider_sprites[-1].direction = "right"
#     # $ slider_sprites[-1].x = 0   # or whatever x offset the bar starts at
#     # $ slider_sprites[-1].y = 0   # match bar's y position on screen


#     # # --- SLIDER ---
#     # $ slider_image = Image("slider.png")
#     # $ slider_transform = Transform(child=slider_image, zoom=0.5)
#     # $ slider_size = (int(48 / 2), int(66 / 2))


#     # $ slider_sprites.append(slider_SM.create(slider_transform))
#     # $ slider_sprites[-1].type = "slider"
#     # $ slider_sprites[-1].direction = "right"
#     # $ slider_sprites[-1].x = 0
#     # $ slider_sprites[-1].y = 0

#     # show screen game_bar

#     init python:
#     slider_x = 0
#     slider_speed = 2
#     slider_stop = False
#     slider_direction = "right"
#     slider_bar_width = int(545 / 2)

#     def slider_update(st):
#         global slider_x, slider_speed, slider_direction

#         if slider_direction == "right":
#             if slider_x < slider_bar_width:
#                 slider_x += slider_speed
#             else:
#                 slider_direction = "left"
#                 slider_speed = 2
#         elif slider_direction == "left":
#             if slider_x > 0:
#                 slider_x -= slider_speed
#             else:
#                 slider_direction = "right"
#                 slider_speed = 2

#         renpy.restart_interaction()
#         return 0 if not slider_stop else None

#     # screen game_bar():
# #     fixed:
# #         xsize 1920
# #         ysize 1080
# #         # Safe zone — on top of bar, fixed position
# #         add "safe-zone.png":
# #             zoom 0.5
# #             xalign 0.5
# #             yalign 0.9          
# #         # Bar — centered near bottom of screen
# #         frame:
# #             xalign 0.5
# #             yalign 0.4
# #             xysize slider_bar_size
# #             image "game bar.png"
# #             add slider_SM
# #         # Slider — moves left/right
# #         add "slider.png":
# #             zoom 0.5
# #             anchor (0.5, 0.5)
# #             ypos 0.9 * 1080