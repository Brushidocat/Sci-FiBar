# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

# The game starts here.

define red = '#f31b1b'

label start:
    $ flash = Fade(0.5, 0, 0.5, color="#FFFFFF")

    scene capsule

    ##sci fi bara game, with multiple gender options and genital options. You play as an upcoming bartender with a new, teleporting bar. 
    #puzzle game? Visual Novel Game? Management sim? 
    play music ecumentropolis
    "Today was supposed to be another day." 
    play sound alert
    "Beep-Beep! Beep-Beep!"
    "You wake and automatically tilt your head to check the clock."
    "6am. You have 1 hour to get to work. With a soft sigh, you push yourself and sit cross legged on the thin mattress." 
    "Like most cheap apartments in this city, the room is a capsule, made to minimise space and any unnecessary luxuries. It was modeled after the old century spaceship pods from so long ago." 
    "You can't even stand up without hitting the ceiling. But, at least everything's in arm's reach."
    "You even managed to afford a little sink for yourself for water. Convenient!"
    "It's time to start the day. What do you need to do first?"

    menu newday:
        "Wash your face." if not washface:
            $ washface = True
            "There's no time to wait for the water to heat up, so you quickly splash your face with the freezing liquid, then dry your face quickly with a handtowel you left hanging on a hook."
            show capsule with vpunch
            "{i}Thump thump thump{/i} went the ceiling above you."
            jump newday

        "Brush your teeth." if not brush:
            $ brush = True 
            "Your brush is bristly, might be time to change it soon. If you had the money, you'd get those fancy self cleaning UV ones they keep showing on the trains."
            "You hear a moan through the ceiling."
            show capsule with vpunch
            jump newday

        "Put on your uniform." if not uniform: 
            $ uniform = True 
            "The right wall has several knobs, you pull out the middle one and it reveals your clothes, stuffed in there a little haphazardly just like you left it yesterday. You pull it out."
            "Bright orange. Its trademarked bright orange actually glows a little in dim light. It automatically tells everyone exactly what company you work for."
            "With practiced skill, you shuffle out of your pyjamas and into the jumpsuit. Then you put on your thick plastic boots." 
            jump newday
    show capsule with vpunch
    "The thumping's been going on for a while, and honestly you're kind of used to it at this point. Judging from the moans you kept hearing, those thumpings was a bed being violently rocked around." 
    "The people above you have been going, on your count, since 3am and showed no sign of stopping."
    

    menu feelings: 
        "You felt jealous.": 
            "It's a goddamn weekday and they can afford to have sex for the whole night? What kind of job did they even do?"
        "You felt annoyed.": 
            "Seriously? 3am? Couldn't they be more considerate to people who had to work in the morning?"
        "You felt aroused.": 
            $ libido += 1
            "You were tempted to ask if you could join in. And you would, if Toby wouldn't have your head if you were late {i}again{/i}"

    "You take some WorkBars(tm) from a drawer, and start to munch them as you push open the hatch-like door to your house. They're supposed to be pancake-flavored, but honestly they just taste like concrete, with the texture of dried rubber."
    "Wiping crumbs off your mouth, you press the door handle, and it opens smoothly."

    scene city_demo with flash
    play music binary_suns
    #show city 

    "Ah, good ol Silicon City. Named after the resource used in pretty much everything tech, it was a giant city hub of corporations of all stripes. And the largest was BluBal co, the company you work for."

    "Flying cars zip past long mandated routes, neon billboards proclaim their product was better than all of the others without actually saying what the product did."

    "Outside, the thumping was even louder, and their voices even clearer." 
    show city_demo with vpunch

    mystery "Harder baby!" 

    #oral sex scene here? 

    "...At least someone is having fun."
    
    "But you can't dwell on that now, it's almost 7, you have a job you need to get to!"

    "You scramble out into the walkway and manage to catch the hoverbus just in time."

    "People have already crowded in for the morning commute. You carefully step over tails, dodge horns, and evade tentacles before managing to find a little corner for youself amongst the bodies."

    menu: 
        "Bluebal Warehouse no.669":
            "The warehouse was big, and stonewalled, a mix of brutalism and that coporate blend of white and the trademark colors that was so common, and yet so souless."

    #make screen for a map? 
    

    "The front entrance is for the big corporations and sponsers, with big fancy walls and mints at the front desk. Employees like you? You take the smaller side entrance right next to the trashcans."

    scene hallway
    with dissolve

    "Silver grey walls outline a long thin tunnel outlined with flourescent light. The floor was cleaner than usual, no signs of Workbar(tm) wrappers or empty cans of ENRGY(tm), Was an executive coming in today?"

    show benjy default
    
    "There's someone you don't recognise in the hall today too. With bright white bunny ears, and a sparkling clean yellow janitor uniform, he was mopping the floors with determination. His back was turned to you, revealing a twitching rabbit tail." 
    "As you approach him, he turns, spots you, and perks up."

    mystery "Good morning!"

   

    menu: 
        "Good morning.":
            $ benjyStats.affection += 5
            $ greetbunny = True
            "The bunny eared janitor gives you a happy smile, clearly delighted."
            "He seems to be raring up for some sort of conversation."
            menu: 
                "(Let him talk.)": 
                    jump rabbitconvo1
                "(Continue walking.)":
                    "When you simply walk past, the bunny seems to droop a little bit, but he continues humming along."
                    jump Continue1
        "(Ignore him)":
            "You walk past him. His bunny ears droop, before he busies himself again with sweeping the corridor."
            jump Continue1 

    label rabbitconvo1: 
        mystery "Did you have a good commute?"
        "He speaks as if trying to recite a book as enthusiastically as possible. Practically vibrating with nerves."
        menu: 
            "It was fine.": 
                mystery "Good!"
                mystery "The trains at this hour can be a nightmare! Everyone gets squished together, and my legs tend to hurt after a while."
                mystery "I walked here myself. Nothing like a morning job to get you all pumped up!"
                "Wait, that didn't sound right."
                "He stares at you with bright, innocent eyes. It doesn't seem like he's noticed the slipup."
                jump rabbitconvo2

    label rabbitconvo2: 
        menu: 
            "Don't you mean jog?": 
                mystery "Ah."
                "His face freezes for a good second. His ears twitches, then they simultaneously flop down."
                "The smile doesn't leave his face."
                mystery "Yes. That is what I meant."
                "Oh dear."
                mystery "N-not that a morning job isn't bad either!" 
                show benjy default with vpunch 
                mystery "I've-I've had plenty of morning jobs! And night jobs! I love jobs! But this is the best one!" 
                show benjy default with hpunch 
                mystery "I am on this job!" 
                show benjy default with vpunch 
                mystery "I promise I won't blow it!" 
                show benjy default with hpunch 
                "Before you could calm him down, he shouts-perhaps unintentionally."
                show benjy default with hpunch 
                mystery "No blowing on the job!"
                "He says it loudly enough to echo across the corridor. Blow...job...blow...job.."
                "He immediately claps his hand over his mouth as he realises what he just said."
                "There are so many jokes you could make right now. And looking at him right now, he seems aware of it too."
                "He clutches the mop like a crutch and a shield all at once."
                mystery "..."
                you "Is this your first-uh-job?"
                mystery "Yes. At least-a job that paid well. I've only ever been able to get part-time. Today's my...first day."
                "That explains it."
                mystery "And I just made a se-a se-an inappropriate innuendo. In front of my senior."
                mystery "Please don't fire me." 
                you "I literally can't."
                mystery "..."
                mystery "Please don't talk to anyone that can fire me."
                "He looks so scared it's almost criminal to try and tease him."
                "But you could."
                menu: 
                    "I won't, promise.": 
                        $ charm += 1 
                        $ benjyStats.affection += 5
                        you "You didn't do anything wrong." 
                        "He seems to relax slightly."
                        jump rabbitEnd
                    "You know, I don't mind morning jobs either.":
                        you "Nothing like that to perk you up in the morning."
                        mystery "Oh, yeah! I used to work at a adoption center cleaning up before opening. It was great!"
                        mystery "Sure, it was tough. I had to be careful not to step on a slugdog pup's tail. You never know what might happen." 
                        mystery "but greeting the animals everyday was the bes-you were talking about the other kind of jobs weren't you."
                        you "..."
                        mystery "..."
                        $ benjyStats.affection += 5
                        $ benjyCorruption += 1 
                        "He turns bright red. Those there's a little embarassed smile on his face as he struggles not to laugh."
                        "He doesn't seem to have calmed down, exactly, but at least he's not on the point of a nervous breakdown."
                        jump rabbitEnd
            "(Don't bring it up.)":
                $benjyStats.affection +=5
                "He takes your silence as a chance to continue talking."
                mystery "Such nice weather today too! Love the fresh air!"
                "There is no such thing as fresh air around Blubal, but you suppose it's fine."
                "Bunny man keeps talking to you, mostly pre-rehearsed small talk."
                "He seems genuinely happy to have a chat with you, his ears swivel to face you everytime you speak."
                "You find out quickly that he has 23 siblings, lived in Sector 6 for most of his life until he managed to get to community college, which he then worked 3 part-time jobs at once until he managed to become the day janitor for Warehouse 669."
                mystery "I was so happy when I finally got the call, I almost made a dent in the ceiling!"
                mystery "I thought there was no way they'd actually give me the job, I mean, sure I had the experience, I used to work in a pet shop after all, but still! I was sure they had plenty of workers already!"
                mystery "Um-hey, did you know the last janitor? Was he...fired?" 
                mystery "Not that I mean to gossip but-I'm just not sure if I'm doing okay. I don't want them to regret hiring me."
                "Hm. You did actually remember the last janitor. He was fired for indecent exposure after some execs caught him canoodling with someone in a storage closet."
                "As you stare into the bright, innocent eyes of the bunny boy in front of you, you decide to..."
                menu: 
                    "Keep it vague.":
                        $ benjyStats.affection += 5
                        you "You're fine."
                        mystery "R-really?"
                        you "Yeah, really. He was-well, you're a lot better than he was, to be honest."
                        mystery "I...see."
                        mystery "Thank you. That-actually helps a lot. I still feel bad for him of course! But...I'm glad I'm doing a good job."
                        jump rabbitEnd
                    "Go into all the details.":
                        $ benjyStats.affection += 5
                        $ benjyCorruption += 1 
                        "He turns brighter and brighter red as you describe exactly what position he'd been in when they found him. And the lack of boxers, and the state of the other guy."
                        "By the time you're finished, he can't even look at you, his knees are pressed together tightly. But from the way his tail is wagging, he doesn't seem too uncomfortable."
                        mystery "That was very-um-informative! And-and unprofessional!"
                        mystery "I promise I won't do {i}that{/i}."
                        mystery "It's...nice to know that I probably can't mess up that badly."
                        "You hope so too."
                        jump rabbitEnd

                

    label rabbitEnd: 
        "Suddenly, the Bunny's eyes went wide."
        mystery "Oh no! You haven't clocked in, have you?"
        mystery "W-wait, did I even introduce myself?"
        mystery "Omigosh-I'm such a klutz!"
        ben "I'm Benjamin! Benjamin Binnuy, but everyone calls me Benjy, pleased to meet you!" 
        ben "Oh, here! As an apology."
        "He gives you a small, blue wrapped bar. It's a WorkBar(tm), much like the one you ate before coming here."
        ##$ Inventory.add_item(Item('Blueberry Workbar(TM)', "", "Food", 'Marginally tastier than the Pancake WorkBars(tm). Gives you a little energy', category="food"))
        ben "Blueberry-flavored things are my favorite! One bite of this gives you energy for the rest of the day!"
        ben "Thanks for talking to me. It was nice."
        you "Sure, no problem."
        ben "I shouldn't be keeping you. Have a good day!"
        jump Continue1       

label Continue1: 
    play music deepscan fadeout 1.0 fadein 1.0
    hide benjy default
    "You exit the hallway and place a hand on the big double doors. Cold seeps into your skin. Deep breath."
    play sound dooropen
    "You push. The doors give way smoothly under your palm."

    scene warehouse2

    "The warehouse proper was massive, but the feeling of claustrophobia doesn't dissipate. From floor to ceiling were massive shelfs, filled with boxes of all sorts of sizes and shapes."
    "The space between each segment could get so narrow you had to turn sideways."
    "Above your head were walkways weaved together with conveyor belts, pushing boxes to and fro to their proper places."

    "You walk to the scanner bay, where you spot a familiar figure with two cups in his hands and a tail flicking so wildly it looks like a snake."

    show tobyas default

    "Tobyas, also known as Toby, is your coworker. A little more experienced, a little older. It took about a month for him to start talking to you, but you like to think you'd become friends."

    "He glares at you."

    toby "You're late." 

    menu: 
        "Hello to you too, Toby.": 
            "Toby clicks his tongue and shakes his head."
            toby "Was waiting for you."
            toby "Come on, it's time to work. Otherwise the head's going to be on my ass again."
        "You're too early.": 
            toby "No such thing."
            you "Toby, what time did you come in?"
            toby "On time, like you're supposed to be."
            you "Toby, you have to sleep."
            toby "I'll sleep when I'm dead."
            "He says it so seriously you're only half-certain he's joking. Even then..."
        "Met someone." if greetbunny: 
            you "New guy wanted to chat."
            toby "Janitor? Kind of jumpy?"
            you "Yeah. He was cleaning the hallway."
            "Toby nods."
            toby "'Bout time they got a new one." 
            toby "He should probably tone it down a notch. I could hear him vibrating from across the room."
            you "Hey, weren't you nervous when you first got onboarded?"
            toby "No."
            you "Liar."

    toby "Anyways."

    "He pushes one of the plastic cups towards you."

    toby "Here. Machine made too much. Don't spill. I'm not cleaning after you."

    "The cup he hands you is filled with a hot liquid. Your preferred drink, in fact-"
    menu: 
        "Tea.":
            $ favDrink = "tea"
        "Coffee":
            $ favDrink = "coffee"
        "SynthFuel.":
            $ favDrink = "SynthFuel"
    
    "It's Blubal Co brand, not great, but not terrible either. One sip is enough to make you open your eyes just a bit wider, which is crucial for this job." 

    you "Thanks."

    "With one hand, you take a scanner off the rack. A clear BluBal co logo is emblazoned on the metal." 
    play sound scanner
    "As you hold it, the tablet scans your handprint, and displays both your name and your assignment for the day."

    $ player_name = renpy.input("What's your name?")
    $ player_name = player_name.strip()

    if player_name == "":
        $ player_name = "Yuu"
    
    "Of course, within the database, you were 12-900SC. Your work ID."

    "The scanner quickly lists all of your tasks for today. Inspection, labeling, organisation in Sector C. Nothing you couldn't handle."

    toby "I'm on labeling. You?"

    you "Same here."

    "Toby doesn't say anything more. Instead, he turns around and walks deeper into the warehouse. You follow suit."

    toby "Remember to use the cart this time."

    you "Right."

    "You walk with Toby to your respective places on the conveyor belt and get to work." 

    hide tobyas default

    "It's fairly monotonous and hard labor. At your designated pile of boxes, you read pick a box, scan the QR code, print the label, double check the contents, then lug the box into the right shelf."

    "Rinse and repeat. Almost meditative. A switch in your brain flicks, and you run on autopilot for a while."

    "There's no chance to talk with other people, what with how much you're moving around."

    "Though, as you're working, you hear two voices around the corner. It sounds slightly worried."

    "You pause, and catch the faintest glimpse of the security camera above you. Is it...staring at you?"
    
    menu: 
        "Listen in.":
            mystery "...Can't believe Larry's gone."
            mystery "Yeah, he was supposed to get promoted soon. Instead now I have to talk to that damn automated voice everytime I need to repair something."
            mystery "Isn't it against that-that law they passed a while back? About replacing people with automated labor?"
            mystery "It was because of energy stuff, you know. Too many robots means not enough power to run anything else."
            mystery "If they can prove they're being 'energy sufficient' enough, they can bypass it entirely."
            mystery "Shit. I need this job man,"
            mystery "You mean you want to keep staring at that hot inspector's ass, right?"
            mystery "Hey, you can't talk. I saw you eyeing that big guy around him too."
            mystery "He could crush me and I would thank him. Maybe that's why they keep going to the basement so often. Water leaks my ass."
            mystery "Ew, TMI, dude."
            "The voices fade in the distance. A little whirring sound catches your ear, and you look up. The camera is staring right at you."
            "Quickly, you get back to work."
            $ listenin = True 
        "Don't listen in.":
            "It's none of your business."
            "You walk away from the two whispering voices, and the camera overhead." 

    "You actually managed to finish faster than usual. Maybe if you kept this up, you could go home to your tiny coffin house quicker."

    "You were about to your next station when you hear a voice call out."

    show tobyas default

    toby "Hey."

    "You pause and turn around. Toby was standing in front of you, wearing an expression you'd never seen on him before."
    if listenin: 
        show tobyas default with vpunch 
        toby "Don't eavesdrop on the clock. Do you want management on your ass?"
        "He looks...angry? Angrier than what you'd expect from such a small thing. His fur is slightly raised." 
        "But then he seems to catch himself. Or maybe he saw your confused expression."
        toby "...Sorry, that was a little harsh."
        toby "Things have been...tense lately. New cameras. New people."
        toby "It's out of both of our paygrades."


    toby "Forgot to mention something. Been wanting to congratulate you."

    you "For what?"

    toby "Your first year."

    toby "So...congrats."

    "Oh. Toby stands as recognition floods your brain." 

    "It's been a full year since you got the job. You'd almost forgotten. Before you could respond, however, Toby had already turned around." 
    "He went back to separating boxes as if he hadn't said a word."

    "Memories swirl around in your mind, and as you return back to your station, you find yourself caught in their vortex."

    scene black with dissolve

    "The interviewer was a stern looking older woman wearing a blue suit, it marked her as being part of the coporate division of BluBal Inc." 
    "You wonder if she had once been like you were now, trying to get a job through an entry level position, worked her way up and was now facing a mirror of what she used to be." 
    "From the look of her, she didn't like what she saw."

    interviewer "Name?"

    "You told her your name, and she quietly types it down on her tablet."

    "There's a strange humming in the air. From the flourescent lights, maybe. Or the poor overworked aircon blasting above you."

    interviewer "Gender?"
    

    menu pronouns: 
        "Male":
            $ pronoun = "he/him"
            $ isMale = True
            "Is that correct?"
            jump doublecheck
        "Female":
            $ pronoun = "she/her"
            "Is that correct?"
            jump doublecheck
        "Non-Binary":
            $ pronoun = "they/them"
            "Is that correct?"
            jump doublecheck
        "Other":
            "The interviewer purses her lips, as if calculating the miniscule amount of time it's going to take to fill out your pronouns."
            "It wasn't bigotry. No, bigotry would mean emotion. In Blubal company, if you didn't fall into neat boxes, you were wasting time. And that was the most cardinal sin."
            jump pronoun_system
            
        "Is this really necessary?" if not necessary:
            "She lets out a low sigh."
            interviewer "BluBal Company policy article 56 states that all interviewers must verify identities to their application sheet to avoid falsification and impersonation." 
            interviewer "Failure to comply will result in immediate termination."
            "Yikes. Better not test her right now."
            $ necessary = True
            jump pronouns 

    label pronoun_system: #This is the copyable pronoun system
           
        label pronoun_label_1:
            
            $ they = renpy.input("(Please type out your pronouns, press enter once you're done! This will be your 'they')") #This allows the player to type a response to the question.
            $ they = they.strip() #if spaces were left behind the typed pronoun, these are removed
            $ they = they.lower() #regardless of the capitalization in the player's input, it is now lowercase. e.g. if 'They' is the player input, it is now 'they'.
            $ They = they.capitalize() #this is a seperate version of the pronoun, where the first letter in the pronoun is uppercase. This makes it possible to start sentences with a pronoun. e.g. if 'they' is the player input, it is now 'They'.
            
            if they == "": #if nothing was typed in, Eli will prompt the player to type the pronoun again.
                e "Please try again."
                jump pronoun_label_1
        
        label pronoun_label_2: #same code structure as pronoun label 1; this can likely be reduced to one label by using a loop of some kind
            
            $ them = renpy.input("(Please type out your pronoun for 'them' and press enter once you're done.)")
            $ them = them.strip()
            $ them = them.lower()
            $ Them = them.capitalize()
            
            if them == "":
                "Please try again."
                jump pronoun_label_2
                
        
        label pronoun_label_3:
            
            $ their = renpy.input("(Please type out your pronoun for 'their' and press enter once you're done!)")
            $ their = their.strip()
            $ their = their.lower()
            $ Their = their.capitalize()
            
            if their == "":
                "Please try again!"
                jump pronoun_label_3

        label pronoun_label_4:
            
            $ theirs = renpy.input("(Now 'theirs', press enter once you're done.)")
            $ theirs = theirs.strip()
            $ theirs = theirs.lower()
            $ Theirs = theirs.capitalize()
            
            if theirs == "":
                "Please try again!"
                jump pronoun_label_4
                
        
        label pronoun_label_5:
            
            $ themself = renpy.input("(Please type out your pronouns for 'themself' and press enter once you're done!)")
            $ themself = themself.strip()
            $ themself = themself.lower()
            $ Themself = themself.capitalize()
            
            if themself == "":
                "Please try again!"
                jump pronoun_label_5
    label doublecheck: 
        "So, just to double check. [they!c] went to get [their] bike [themself], but it wasn't [theirs], is that correct?"
        menu: 
            "Yes":
                interviewer "Good, let's continue."
            "No.":
                interviewer "(Sigh) Alright, let's try again."
                jump pronouns

    "(You can change these pronouns later in the preferences tab!)"

    "The interviewer sighs deeply and updates the dossier. You stiffen slightly in your chair. This was it. The big question. You could sense it."

    interviewer "Why do you want to join this company?"

    "Her voice is cold and clinical. A tad bored too. She's probably had to say that question thousands of times."

    menu: 
        "Exploring new places.": 
            default explore = True
            "You always wanted to go on a ship and travel the universe out there."
            "Learning new cultures, seeing new sights, Blubal is such a large company that has large outreaching potential. If you played your cards right, you hoped you could see the stars."
        "Meeting new people.": 
            $ charm += 1 
            "There's so many people in the world, with different thoughts, ideas, views...bodies. You left that last part out though. You knew through Bluebal, you'd get to meet thousands of people and learn their stories."
        
        "Working in a prestigious company.": 
            $ skill += 1
            "It's not exactly flattery if it's the truth. BlueBal is everywhere, and had so many services to their name that fall pretty outside just delivery." 
            "Manufactoring, Logistics, even entertainment like e-books and movies."
            "Working at Blubal, with it's unique broad structure, had both the width and depth to take you pretty much anywhere."

        "Just needed work.": 
            $ intimidation += 1
            "Simple and clean. Maybe not the best thing to say in an interview, but it was honest. So...that counted for something. Right?"

    "As you state your answer, you see absolutely no change in her expression."
    interviewer "I see."

    "She doesn't write you answer down."

    "That probably should have been the first warning." 

    "You don't remember the rest of the conversation. It was mostly small talk, with occasional scribbling."

    "Soon, you were given a small package with your uniform and the location of your workplace. You met Tobyas, who became your senior." 

    "And now a year had gone by. It says a lot that you can't seem to remember most of it."

    "No matter why you chose the company, you weren't even close to your goal."
    "Maybe you'd never get it."

    scene warehouse2 with dissolve
    show tobyas default

    toby "[player_name]? Hey."

    "You blink back into the present, Toby gives you a slight look and a narrowed brow."

    toby "You spaced out. Don't do that again. Otherwise you're going to lose a toe." 

    toby "I'm not letting you break my no-accidents streak. Again."
    
    toby "...You alright?" 

    "That's a good question."

    "How do you feel?"

    menu: 
        "Accomplished.":
            "A whole year as a worker in Blubal! A drop of pride seemed to warm your chest a little."
            you "I'm surprised I lasted this long."
            "Toby huffed, a soft puff of air you knew was his version of a laugh."
            toby "It's worth it."
        "Mild despair.": 
            "A whole year? Wasn't this just supposed to be a temporary job? Your salary was shit. You're barely keeping rent on your capsule house."
            "A feeling overcomes you. Not quite enough to sink you to your knees, but enough to make you stare down at your cup of [favDrink] with glassy eyes."
            you "I didn't even realise I'd been here that long."
            toby "Time goes fast, huh?"
            you "Yeah."
        "Hollow":
            "It doesn't mean much to you."
            "After all, you don't remember most of it. Most of last year was a blank, nothing but dull impressions of converyor belts and the occasional trip in the delivery truck."
            you "It was fine."
            toby "Right."
            "Toby's tail goes a little still as his eyes narrow."

    toby "You've kept up with me. That's saying something." 

    toby "If you keep your head down, you'll probably get a good bonus soon."
    #gift system, drinks you made yourself can work, but you have to figure out what kind of drinks will please what person. 
    #If you make one fulfilling all of the requirements, you might be able to convince them to do something for you! 
    #If they like you enough, you can have smex with them. Of course, the requirements for that varies from person to person.
    "The silence between you is long, and a little awkward."

    "He looks down at his coffee cup. The catonian doesn't take a sip, he just fiddles with the rim. Then he puts it down on the floor." 

    "With one massive bicep, he scratches the back of his head."

    toby "Do you drink?"

    "That was out of the blue."

    menu: 
        "Yeah I do!": 
            $ playerdrink = "Yes"
            toby "G-good."
            toby "Well, unless you've been drinking on the job."
            "Suddenly he squints his eyes."
            toby "You haven't, have you?"
            you "No."
            toby "...Good. Anyway."
        "Sometimes.": 
            toby "Right. Makes sense."
            toby "It's normal, everyone drinks sometimes."
            "You've never seen Toby act this weird before."
            $ playerdrink = "No"
        "Not really.": 
            $ playerdrink = "Sometimes"
            toby "I-I see."
            "He looks suddenly nervous again."
    you "Why do you ask?"

    toby "I found a place." 

    toby "Drinks are cheap." 
    
    toby "...It's clean. And quiet."
    if playerdrink == "No":
        toby "I think there's mocktails too, so you'll have stuff there."

    "He pauses."

    toby "Close by, too." 

    "Again, he falls silent."
    menu drink: 
        "Sounds nice.": 
            toby "I think it is. Haven't been inside myself."
            you "How come?"
            "Toby remains quiet."
        "Do you want to go?": 
            toby "Yes."
            "He says it so quickly it surprised you. It seems like he surprised himself, actually. His tail freezes before swaying even more fervently."
        "I didn't know you drink.": 
            "Toby raises an eyebrow"
            toby "I drink. Sometimes."
            "He looks away for a moment. His tail starts swishing behind the back of his legs."
            toby "Usually alone."
            you "Usually?"
            toby "With exceptions."
            "He glances at you under the brim of his hat. The orange of his irises seem to glow a little as they stare at you."
    toby "It's-With-with you, I mean. Cos it's-whatever."
    toby "My treat, I-You're my junior, and it's been a year-Damn it."
    "Slowly, his hand moves to his temple."
    toby "Just-You don't have to say anything right now. I-I understand if you're busy." 
    toby "But if you want to go, wait for me at the parking lot. I'll be there." 
    "Then abruptly, he turns away."
    
    ## if not said yes, toby doesn't call you 
    menu: 
        "Wait, Toby-": 
            "He stops."
            "Then slowly, he turns around expectantly. His ears are immediately angled towards you."
            menu: 
                "Thanks.": 
                    $ tobyStats.affection += 10
                    "The word seems to carry too much. And yet just enough."
                    "Toby doesn't speak, he just nods, and turns."
                "I'll see you there.": 
                    $ saidYes = True 
                    $ tobyStats.affection += 10
                    "Your voice echoes a little. Your heart beats a little faster."
                    "His shoulders relax slightly. His brows shoot up, and his tail freezes for a half-second."
                    toby "Mm."
                    "He tilts his head in a quick nod. His bright white fur makes it easy to see his cheeks have heated up."
                "It's a date.": 
                    $ saidYes = True 
                    $ tobyStats.affection += 20
                    "Toby goes completely still, he doesn't move, but he ducks his head and pulls his hat over his face, as if you couldn't see the heat bloom on his ears."
                    toby "Gmgd-yeah." 
                    "Was that a yes? Before you can ask, he's walking a little faster."
        "(Let him go)": 
            "You watch his broad back for a few seconds, before going back to work."
    
    #background black.
    scene black with dissolve

    "He will wait for you."

    "He will wait for you until the snow started. Until the lights in the nearby buildings turn on."

    "He will wait until his phone tells him the final train is in ten minutes. And then he will leave, with a heavy heart, cursing himself in underneath the clacking of the traintracks and the sway of the handrails."

    "He will regret it."

    "Because you don't come in the next day. Or the next."

    "Or ever."

    scene warehouse2

    play sound scanner

    "Beep beep!"

    "Your scanner vibrates in your hand. You pull it up and read the analog text inside." 

    "New Task Assigned!" 

    "Delivery: 1 Box, 2kg, ID 696969-B. Address: 56 Seax Avenue, B1-03."

    "To: Mamoru, Hitoshi."

    "Warning! Package is marked: Fragile, HIGH PRIORITY, URGENT RATING: RED." 
    "Please collect package at: Aisle 4, section 2. Designated Vehicle: MagScooter 35."

    "A red urgency rating? You'd never seen that before. Those were reserved for the actually important deliveries. The ones to big mansions or highrise penthouses or even spaceships."

    "But you'd never heard of any of those things in Seax Avenue. That place was part of the oldest sector of Silicon City, before your species had even discovered aliens existed. No spaceships there." 

    "Who was this Mamoru person?"

    "Well, whoever he is, you had a package to attend to!"

    ##Scene 1

    "You located the box quickly. It was the only one in that entire section, which was even more unusual. Barely larger than a shoebox, yet it occupied the entire meter long square." 

    "And it was covered in warning stickers marking it as Fragile."

    "You pick it up gently, and tuck it under your arm."

    "MagCar 35 was old, clunky, but solid. No biometrics like the newer models, so you have to grab it's key from the lockers. And a helmet too."

    "You shove the package into a cube-like backpack left on a table, and adjust the straps so that there's no shaking."

    "A few flicks of some levers, a button push, then a key in the ignition got the car rumbling to life. Slowly, it began to lift slightly off the ground."

    "When was the last time you were in one of these things? Too long." 

    "Which was ironic, because you were pretty sure that your Magbike license had been the only thing that got you the job in the first place."

    "The monitor blinks at you, levers and buttons blinking as you drive out from Blubal's car park into Silicon City proper." 

    scene skyline 

    "The city skyline is crystal clear as you cross the bridge. Wind rushes past your ears and tugs at the loose folds of your uniform. Your lungs burned cold with every inhale."

    "Real blue sky. Not as vibrant as Bluebal's patented blue, but there was something to it that lifted your heart."

    "Freedom. For a moment. Only a moment."

    "Soon the neon sign declaring Seax Avenue caught your eye. Reluctantly, you had to slow down." 

    scene apartmentoutside
    
    "The building itself is a relic. Exposed brick, iron railings. There's grime and cracks trailing down the white walls."

    "You kick the magscooter's stand easily into place, lock the scooter, and take off the helmet. Sweat cools against your skin."

    "Then, shifting your precious package once, you push the door open."

    scene apartmentinside

    "The ground floor is empty, grungy, and looks like it's halfway being taken down. Tarps are covering sections of the floor."
   

    label groundfloor_seax: 
        menu:
            "Check Elevator": 
                jump elevator 
            "Check Door": 
                jump door
            "Check Posters": 
                jump posters
            "Check Stairs": 
                jump stairs 
            "Check Vending Machine.": 
                jump vendingmachine 
        ##Add image map here. 

    label vendingmachine: 

    ## clickable scene? 

    label posters: 
        "You find posters caking an entire corkboard. There's band posters, ads for brands you don't recognise, and graffiti coating every centimeter."
        "There are only two posters legible right now. One is plain, the other has large red text on it."
        menu postercheck: 
            "Check the plain poster":
                "It's very simple and to the point."
                "{i}Bar M Opening Tonight, B1-04.{/i}"
                jump postercheck
            "Check the red poster": 
                "Someone's scribbled angry red words between the margins."
                "{i}Demolition Notice"
                "{i}Due to rising costs, this building has been sold and will be demolished in one month. Energy saving costs will be implemented immediately." 
                "{i}For all inquiries please {color=[red]} (DO NOT) {/color} ask the security guard, located at the ground floor next to the entrance."
                jump postercheck
            "Leave it be.": 
                jump groundfloor_seax

    label door: 
        "You hear something as you get closer towards the door. A large, thick board leans against the wall to the side."
        "It's voices. Thin and tinny. A light is coming through the thick layer of dust coating the frosted glass window."
        menu: 
            "Knock on the door.":
                jump door_convo
            "Leave it alone.": 
                jump groundfloor_seax
    label door_convoStart: 
        "A shuffle, something hollow hits something hard. Then a sharp voice splits the static."
        mystery "What? What do you want?" 
        mystery "I told you all don't interrupt me when the Grand Ball Prix is on!"
        mystery "If it's about those damn lights, I ain't an electrician! Just use your phone or whatever!"
        mystery "Not. My. Problem."
        you "Uh-Delivery!"
        "The voice goes silent for a minute, then it comes back, creeping slow."
        mystery "Is it my dang beer case? Ah ordered that three weeks ago! Just leave it at the door and I'll get it. Er-Eventually."
        you "No-it's for a Mamoru-san."
        "No reply. A brief beat passed before he spoke again."
        mystery "The barman? He's still kicking?"
        "The anger was gone from his voice. Now, it seems more...thoughtful?"
        mystery "Thought that old coot'd died by now. Or moved out in the night. Never saw him leave."
        "It doesn't sound like he's talking to you anymore. When he speaks again, his voice gets a little quiet."
        mystery "So whaddya need?"
        menu: 
            "Can you turn on the lights?" if triedSteps: 
                mystery "The lights?"
                mystery "I put a freaking tape on the switch and it still-"
                "Thump thump Crash. Another can rolls off the table."
                mystery "Always the forking-lights!"
                mystery "Nevermind."
                mystery "Look, I told everyone already to stop bothering me. Higherups aint gonna fix it if they're gonna tear down the building next week."
                mystery "Tell you what-do something for me. Something small. From the vending machine or whatever. I ain't working for charity. Set's a bad precedence."
                you "...Are you going to give me the credits?"
                mystery "Like I said, bad precedence."
                mystery "So?"
                jump giveFood 
            "Nothing for right now.":
                mystery "Well, I ain't going anywhere. Come back when you actually need something."
                jump groundfloor_seax
    label giveFood: 
        mystery "Hey, you got me something?" 
        menu: 
            "Yeah" if Inv.checkIteminInv("Blueberry WorkBar") or Inv.checkIteminInv("Soda"): 
                "You hear a rustling from your left." 
                mystery "Move that plank, will ya?"
                "To your surprise, you find a sizable round hole in the wall. It's sanded smooth and perfectly round."
                mystery "Shove it through."
                "You do so, and immediately the offered item slides through."
                if checkIteminInv("Blueberry Workbar"): 
                    mystery "A workbar? Really?"
                    mystery "At least it's not pancake flavored. Those things taste like balsam wood."
                    jump doorConvo_Success
                else if checkIteminInv("Soda"): 
                    mystery "Cheers." 
                    jump doorConvo_Success
            "I could do something better?" if nsfw: 
                ##enter smexy scene here. 
            "Nah": 
                mystery "Vending machine's right there, unless you're too cheap to spare a few credits for an old man?"
                jump groundfloor_seax
    label doorConvo_Success: 
        mystery "Right, the lights in the basement are off, yeah?"
        mystery "I'll help you out."
        mystery "One sec."
        "Another thing falls over. Then heavy footsteps. You hear a loud click."
        mystery "Right, that should do it."
        you "Thanks."
        "You turn to leave before the voice speaks again."
        mystery "Before you go."
        mystery "Do this Octopus a favor, ey? Check if he's alright."
        mystery "He's a good man."
        
        menu check: 
            "It's against policy.": 
                mystery "Feh. Policy."
                mystery "Fine."
                jump groundfloor_seax
            "I'll try.": 
                mystery "Tell him I said hi." 
                mystery "And that I'll come over soon."
                jump groundfloor_seax
            "What kind of man is he?": 
                mystery "Quiet. Friendly."
                mystery "Never knew him outside of work. I think he has some sort of room at the back where he sleeps."
                mystery "But he kept this place alive, until he just stopped opening. Made sense at the time, he's older than I am."
                mystery "He doesn't deserve being forgotten."
                mystery "Look, are you going to do it or not?"
                jump check 
            "Why can't you do it?" if not nolegs: 
                mystery "Because my prosthetics are basically for show at this point."
                "He says it so bluntly it stops you short."
                mystery "I can't climb down stairs. And the lift's shot."
                mystery "Why did you think I ain't opening the door?"
                "There's not much you can do to respond to that."
                mystery "Let's move on."
                $ nolegs = True 
                jump check 


                
    label elevator: 
        "'Out of Service?' Great. You'll probably have to walk then."
        jump groundfloor_seax
    
    label stairs: 
        "The stairs are caked in dust."
        "You know if you go down, you'd likely be able to go to the basement."
        if lightsout_Basement: 
            "But it's pitch black down there. Whatever light's coming through the windows isn't reaching far."
            "You fumble around a little to see if there's a lightswitch on the wall, but all your fingers meet is air and brick."
        else: 
            "Oh, the guy did manage to turn on the lights. Neat."
        menu basementChoice: 
            "Go down the stairs?": 
                if lightsout_Basement: 
                    if triedSteps == False: 
                        "You only manage to take one step before you feel something round slide under your foot."
                        "Shit shit shit-!"
                        "You only barely manage not to fall before your hand slaps the stair railing."
                        "A metal screw bounces down the stairs and disappears into the darkness below."
                        "With your heart in your ears, you adjust your backpack strap. That was close. Even if you hadn't broken your neck, no doubt the package would have smashed."
                        "What else lurked inside the darkness?"
                        "You probably shouldn't try to go down again without a light source. It was too risky. If only the scanner flashlight wasn't a paid feature."
                    else: 
                        "You're not trying that again. Maybe there's some sort of lightswitch somewhere?"
                        jump basement
                else: 
                    "A soft light flickers overhead audibly. You're not sure if it looks less or more freaky without it."
                    "Posters line the wall, peeling, and they looked like they were scraped off with a rusty spatula, leaving paper and glue behind."
                    "There's puddles and debris on the floor, even a few holes that you, thankfully, manage to avoid." 
                    "Down, down, down you go."
                    jump basement 
            "Try your scanner.":
                play sound scanner
                "You look at your scanner and try to find a lightswitch function."
                "Lightswitch Addon Not Downloaded! If you wish to acquire a new addon, please go to your nearest Blubal tech support hub and pay the minimal fee."
                "....Yeah no."
                jump basementChoice
            "Stay on this floor.": 
                jump groundfloor_seax

    label basement: 
        "The basement is almost as cramped as your apartment."
        "There's a single light in the middle, burning fiercely in a vain attempt to clear out the darkness."
        "Peeling paint on the walls reveals concrete beneath, and the dust piles are almost the size of Benjy."
        "It's so, so quiet."
        "There's three doors, and the last one has the faint outlines of what had to have been a neon sign at one point."
        "{i}Bar M" 
        menu doors: 
            "Check the left door.": 
                "A sign next to the door states it's B1-01"
                "No one answers."
                jump doors
            "Check the right door.": 
                "B1-02."
                "You knock on the door. Nothing."
                jump doors
            "Check Bar M.": 
                "The door's made of thick, heavy wood. Scratches line the edges where the door opened and closed." 
                ## scene door is open 
                "And...it's ajar."
                "You blink. Was it a trick of the dark? But no, the door is definitely a little open."
                "You can even see parts of a polished wooden floor, and the reflection of something ghostly blue behind it."
                "It's flickering."
                mystery "{i}Thought that old coot'd died by now. Or moved out in the night. Never saw him leave."
                mystery "{i}Do this Octopus a favor, ey? Check if he's alright."
                play sound scanner
                "Your scanner beeps, and text appears across the screen."
                "Proximity confirmed! Please leave package at location. Signature not needed for package."
                "Warning! Do not tresspass under any circumstances. Failure to comply will result in immediate termination." 
                jump bigDecision
    
    label bigDecision: 
        "What do you do?"
        "You could go in. The man might be ill, in danger, or worse."
        "You know the old stories, about old people dying in their homes without any intervention. They rot for days until someone finds them."
        "But going in could also cost you your job. And for what?"
        "Not to mention there's bound to be other people that can help. That security guard for one. Even if he can't get down here, maybe he can call someone who can."
        "But..."
        
        menu bigdamndescision: 
            "Knock on the door.": 
                "{i}Thock Thock Thock.{/i} The door swings slightly wider under your knuckles."
                "..."
                "No response."
                jump bigdamndescision
            "Go inside.": 
                $ wentIntoApartment = True
                jump outsideApartment
            "Leave.": 
                "Maybe you can go and get the security guy to check on him." 
                "You tear your eyes away from the blue light and turn around slowly. Sure, you feel bad, but your job was on the line too. Maybe he was simply out and the security guard didn't see him."
                jump outsideApartment
            "Call emergency services." if not callservices: 
                "You pull out your scanner. It has, thankfully, a function to call, but only for very specific numbers."
                "You quickly dial 999 and wait."
                "...Nothing. Not even a dialtone. Weird. Maybe it was broken?"
                $ callservices = True 
                jump bigdamndescision

    label outsideApartment: 
        "{i}{b}Ten minutes ago."
        "{i}A large, heavy shadow moved over the door without a sound. The dark figure is tall, having to bend over the doorframe to avoid hitting it."
        "{i}Silently, it raised a thick paw to its face to reveal an almost laughably tiny device with a screen. Every few seconds, a pulse would emenante from it's center, revealing a single red dot."
        "{i}Right now, the dot was small."
        "{i}Pulse. Pulse. Pulse." 
        "{i}The target is close." 
        menu detect: 
            "Vending Machine":
                "Pulse...Pulse...Pulse..."
                "No, wrong direction. Besides, those workbars were terrible."
                jump detect
            "Check Elevator":
                "Pulse...Pulse...Pulse..."
                "Not even close. Besides, that elevator was a deathtrap waiting."
                jump detect
            "Check Door.":
                "Voices, and the light is on."
                "Not the target, though. The red dot was too small still. Likely a security guard." 
                "So the shadow stays silent, avoiding the windows and cameras. The orders had been twofold, be quick, minimal violence, and leave no witnesses."
                "It would be easy to put a bullet through the guard's skull, right through the window."
                "Better to leave simply leave."
                jump detect
            "Check Stairs.":
                "Pulse-pulse-pulse-pulse."
                "Bingo."
                "With barely a whisper of fabric, the shadow shoves the device back into itself, before starting towards the stairs."
                mystery "Hey, is that you? How's the old ma-"
                "The gun goes off without a sound. It's the thud that rumbles through the floorboards. Dull, and final."
                "After a moment's pause, the shadow continues downwards, then pauses. There's another person in the hallway."
                "Another witness to deal with, then." 
                "Of course, you don't know any of this."
                if wentIntoApartment: 
                    jump inApartment
                else: 
                    jump outApartment
    label inApartment:
        "The bar is as desolate as a graveyard. Wooden chairs are perched on top of tables, while the countertop is a smooth black marble that catches the hint of light from the hallway."
        ""
    label outApartment: 
        ""


                
    label EndDemo: 
        scene bridge_demo
        "Heyo! Writer here."
        "Thanks for trying out my little demo! I'm working by myself atm, with a little help to a bunch of paid and free assets."
        "Please give them some love later!"
        "I'll see how much I can do, things have been busy, but I saw the Bara Game Jam and thought hey, this idea would be perfect for it!"
        "Don't worry, this isn't the end of the story, and hopefully there will be more! More stories, more dateables, and even a few drinks?!"
        "I was inspired a lot by Lustful Desires by Hyao, and by Lust Odyssey, especially by their ability to customise your protag (Sort of)."
        "Thanks for playing, and have a good day!"

    return
