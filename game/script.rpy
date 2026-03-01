define mc = Character("Girl", color="#F8F8FF")

define c = Character("???", color = "#650000")

define f = Character("freak", color = "#ba0000ff")

define m = Character("Mooseman", color = "#980a0a")


screen custom_text():
    text "Good ending":
        xalign 0.5 
        yalign 0.2
        size 80
        color "#FFF"


image cat normal:
    "cat normal.png"
    xsize 1200
    ysize 600

transform continuous_shake:
    # Initial position
    yoffset 0

    # Moves down slightly
    ease 0.2 yoffset 15
    # Moves back up
    ease 0.2 yoffset 0

    # Repeats the action
    repeat

$ point = 0

label start:
    $ point = 0
    play music "night walk.mp3" volume 2.0
    scene night walk at continuous_shake
    with fade 
    
    pause 2.0

    mc"{cps=10}Hah… It’s getting dark. I should’ve gone home sooner…"
    pause 1.0

    scene night walk2 at continuous_shake 
    with fade
    
    mc " I wonder what mum cooked for dinner…" 
    pause 1.0

    scene night walk3 at continuous_shake
    with fade
    pause 1.0    
   
    scene bg zoomedin with fade  
    show girl zoomedin at center
   

    play sound "meow.mp3" 
    c "{cps=10}Mrow...{/cps}"   
    
    show girl turned at center
    pause 1.0

    scene bg horror with fade
    stop music
    pause 1.0
    show cat normal at center with Dissolve(2.0)
    pause 1.0
    
    menu:
        "Pet the kitty":
            jump hell
        "Run away":
            "You run away back home"
            scene yuri house with fade
            "and then she goes back to her loving home with her loving parents which also love her very much. (Was it mentioned that they love her). And eat a yummy dinner.jpg which was made lovingly. :3 "
            mc"hey moms thanks for making dinner… I saw a totally weird cat today."
            jump good_ending

    label good_ending:
        # play music "good_ending.mp3"
        scene black with fade
        show screen custom_text    
        pause 2.0         
        jump end
    
    label hell:
        mc"Aw what a cute kitty"
        mc"Psss pssss here kitty kitty"
        play sound "awkward.mp3"
        c"{cps=10}...{/cps}"
        pause 2.0
        stop sound
        mc"{cps=10}Aw u poor kitty what happened to you?{/cps}"
        play sound "awkward.mp3" volume 2.0
        c"{cps=10}...{/cps}"
        pause 2.0
        stop sound
        mc"where's your mom?"
        play sound "awkward.mp3" volume 2.0
        c"{cps=10}...{/cps}"
        pause 2.0
        stop sound
        mc"DO you think I'm cool"
        play sound "meow.mp3" volume 2.0
        c"mrow"
        mc"Who wouldn't"
        pause 2.0
        mc"Now that I'm looking your kind of ugly"
        play sound "meow.mp3" volume 2.0
        c"meow"
        mc"Sorry!"
        pause 2.0
        jump option2


    label option2:
        menu:

            "pet the cat?":
                play music "bone cracking for cat scene.mp3"
                show cat blood with vpunch: 
                    xysize (1550, 1000)
                pause 0.5

                show cat blood1 with vpunch
                pause 0.5

                show cat blood2 with vpunch
                pause 0.5

                show cat blood3 with vpunch
                pause 0.5

                show cat blood4 with vpunch
                pause 0.5

                show cat blood5 with vpunch
                pause 0.5

                show cat blood6 with vpunch
                pause 0.5

                show cat blood7  with vpunch:
                    xysize (1000, 900)
                pause 0.001

                show cat blood8 with vpunch
                pause 0.8

                show cat blood9 with vpunch
                pause 0.8
                jump drag_under
                stop music
                



    label drag_under:
        play music "falling down sfx.mp3"
        show 1
        pause 0.001

        show 2
        pause 0.001

        show 3
        pause 0.001

        show 4
        pause 0.001

        show 5
        pause 0.001

        show 6
        pause 0.001

        show 7
        pause 0.001

        show 8
        pause 0.001

        show 9
        pause 0.001

        show 9a
        pause 0.001

        show a
        pause 0.001

        show b
        pause 0.001

        show c
        pause 0.001

        show d
        pause 0.001

        show e
        pause 0.001

        show f
        pause 0.001

        show g
        pause 0.001

        show h
        pause 0.001

        show i
        pause 0.001

        show j
        pause 0.001

        show k
        pause 0.001

        show l
        pause 0.001

        show m
        pause 0.001

        show n
        pause 0.001

        show o
        pause 0.001

        show p
        pause 0.001

        show q
        pause 0.001

        show r
        pause 0.001

        show s
        pause 0.001

        show t
        pause 0.001

        show u
        pause 0.001

        show v
        pause 0.001

        show w
        pause 0.001

        show x
        pause 0.001

        show y
        pause 0.001

        show z
        pause 0.001

        show z1
        pause 0.001

        show z2
        pause 0.001

        show z3
        pause 0.001

        show z4
        pause 0.001

        show z5
        pause 0.001

        show z6
        pause 0.001

        show z7
        pause 0.001

        show z8
        pause 0.001

        show z9
        pause 0.001

        show z91
        pause 0.001

        show z92
        pause 0.001

        show z93
        pause 0.001

        show z94
        pause 0.001

        show z95
        pause 0.001

        show black
        pause 0.001
        jump final_hell

        stop music

    label final_hell:
        play music "hell backtrack.mp3"
        scene freaklikingthescreen

        scene freaklickingthescreen with fade 

        scene freaklickingthescreen

        scene freaklikingthescreen with fade

        scene freaklickingthescreen

        scene freaklickingthescreen with fade

        scene freaklickingthescreen

        scene freaklikingthescreen with fade

        scene black

        mc"what...what was that?"

        scene freaklickingthescreen

        scene freaklickingthescreen with fade

        scene freaklickingthescreen

        scene freaklickingthescreen with fade

        mc"WHAT"

        scene freak_standing with vpunch

        mc"thank goodness"

        label freakstanding:
            scene freak_standing       

            f "Hhhhhello!!!! "
            menu:
                "...":
                    f "I'm talking to you"
                    menu:
                        "I'm sorry I was thinking":
                            jump thinking

                        "...":
                            jump jumpscare            
                        

                "Hello?":
                    f "Wow! Hhhi whhhat are you doing hhhhere?"
                    menu:
                        "I’m not so sure myself":

                                f "That’s so real twin I’m always confused"
                                menu:
                                    "Yeah like how do I get out of here?":
                                        label nextscene:
                                        scene freak standing pointing
                                        f "If you were lost, I was gonna point you to the door."
                                        jump mooseman

                                    "You’re a dumb idiot demon and I want to leave.":
                                        label jumpscare:
                                            f "how rude!!!"
                                            menu:
                                                "..." :                                                   
                                                    scene eyes with vpunch   
                                                    play sound "eyesscare.mp3"                                                 
                                                    jump freakstanding
                                                    
                                                "I'm sorry I was thinking":
                                                    label thinking:
                                                    f "yes I suppose thats reasonable"
                                                    jump nextscene                            
                            
                        "I’m just… walking… Why do you ask?":
                                jump nextscene

            
        label mooseman:
            scene scene 11 with fade
            scene scene12 with fade
            scene scene 13 with fade
            scene scene 151 with fade
            
            show mooseman distance with fade

            mc "who are you?"
            m "I am mooseman, this is where I live, who are you?"

            show mooseman talking with vpunch
            play sound "eyescare.mp3"

            

            menu:
                "I don't know":            
                    jump last

                "I don't care":
                    $ point += 1
                    label last:
                        m "Do you know where you are?"
                        menu:
                            "I don't know":
                                $ point += 1
                                m "LIAR!"
                                jump end

                            "Yeah":
                                m "You're a very honest person"
                                label end:
                                        m "Have you lived a life truly free of sin"
                                        menu:
                                            "yes":
                                                $ point += 1
                                                m "Don't me laugh free of sin? HHAAHAHAHAH"
                                                jump endend

                                            "No":
                                                m "Is that so?"
                                                jump endend
        if point >= 2:
            m "You don't belong here. You better start making you way home, have a safe trip"
            jump endend

        else:
            jump endend

        



        label endend:
            stop music
            scene finalfinalscene
            mc "Holy moly that was crazy trip."
            pause 0.2
            mc "It's so dark... I gotta get home now before my mum gets worried"
            return
