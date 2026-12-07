"""
Emotional Go-No Go Task - PsychoPy Coder version
================================================================
Two faces (HAPPY and ANGRY). Participant will be instructed to press the response
key (SPACE in this experiment) for happy faces in 20 trials and for angry faces 
for the other 20 trials.
Press the quit key (ESCAPE in this experiment) at any time to quit.

The output CSV has the columns (phase,conditions_order,condition,curr_face,
actual_resp,rt,correct), so you can analyse your own data with the same code.
"""
# Import modules
from psychopy.gui import DlgFromDict
from psychopy.visual import Window, TextStim, ImageStim, Circle, Slider
from psychopy.core import Clock, quit, wait
from psychopy.hardware.keyboard import Keyboard
from psychopy.event import Mouse
import random
import pandas as pd

# PARAMETERS
ITI_MIN = 0.5 # Shortest ITI between each trial
ITI_MAX = 1.0 # Longest ITI between each trial 
RESP_WINDOW = 1.5 # How long the participant has to respond for each face
FEEDBACK_DUR = 1.0 # How long 'Correct' and 'Incorrect' stays on when feedback is on
RESP_KEY = 'space' # The key corresponding to pressed
CONTINUE_KEY = 'return' # The key corresponding to advance
QUIT_KEY = 'escape' # The key corresponding to quit

### DIALOG BOX ROUTINE ###
exp_info = {'participant_id': '', 'sess_nr':'', 'age': '','sex':['F','M']}
dlg = DlgFromDict(exp_info)

if not dlg.OK:
    print("User pressed 'Cancel'!") 
    quit()

print(f"Started experiment for participant {exp_info['participant_id']}")

filename = f"emotional_go_nogo_{exp_info['participant_id']}.csv"

# Initialize a fullscreen window with my monitor (HD format) size
# and my monitor specification called "samsung" from the monitor center
win = Window(size=(1200, 800), fullscr=False, monitor='samsung')

# initialize a mouse, keyboards, and fixation cross
mouse_1=Mouse(visible=True)
cross=TextStim(win, '+')
kb = Keyboard()
kb_esc = Keyboard()

# where images of faces are saved
faces=["happy.png","angry.png"]

# intialize output dataframe
output_df=pd.DataFrame(columns=['phase','conditions_order','condition','curr_face',
                                'actual_resp','rt','correct'])
trial_index = 0

# create helper function to check for escape button to quit 
def check_escape():
    """Quit cleanly (and keep the data) if ESCAPE is pressed."""
    if kb_esc.getKeys(keyList=[QUIT_KEY]):
        output_df.to_csv(filename, index=False)
        win.close()
        quit()

### WELCOME ROUTINE ###
# Create a welcome screen and show until mouse is pressed
welcome_txt_stim = TextStim(win, text="Welcome to this experiment!",font="Arial",height=0.2,pos=(0,0.3))
welcome_txt_stim.draw()
txt_stim = TextStim(win, text="Click to continue!",font="Arial",height=0.2,pos=(0,-0.3))
txt_stim.draw()
win.flip()

while True: 
    check_escape()
    buttons = mouse_1.getPressed() 
    if buttons[0]:
        break

# --------------------------------------------------------------- Practice Blocks

# Instructions
instruct_AH_prac="""
This is a practice round.

In this experiment, you will see emotional faces (either happy or angry). 

You will respond to the Angry faces with the spacebar key. 

You will not be responding to the Happy faces (Do Not press any key). 

(Press ‘enter’ to start the experiment!)
 """
instruct_HA_prac="""
This is a practice round

In this experiment, you will see emotional faces (either happy or angry). 

You will respond to the Happy faces with the spacebar key. 

You will not be responding to the Angry faces (Do Not press any key). 

(Press ‘enter’ to start the experiment!)
"""

# Creating trials in practice blocks 1 and 2

practice_blocks = [{"instruct":instruct_AH_prac, "go_face":"angry", "trials":['angry','angry','angry','happy'], "end_text":"First practice round finished.\n\n Press ENTER to continue."},
                    {"instruct":instruct_HA_prac, "go_face":"happy", "trials":['happy','happy','happy','angry'], "end_text":"Now you are ready for the experiment.\n\n Press ENTER to continue."}]

for block in practice_blocks:
    # draw the corresponding instructions and start practice block when return is pressed
    instruct_txt = TextStim(win,text=block["instruct"], alignText='left', height=0.085)
    instruct_txt.draw()
    win.flip()

    kb.clearEvents()
    while True:
        check_escape()
        keys = kb.getKeys(keyList=[CONTINUE_KEY])
        if keys:
            break
    
    # shuffle practice trials
    trials = block["trials"]
    random.shuffle(trials)
    
    for face in trials: 
        # display fixation cross for this trial's ITI
        iti = random.uniform(ITI_MIN, ITI_MAX)
        iti_clock = Clock()
        while iti_clock.getTime() < iti:
            cross.draw()
            win.flip()
        
        # display corresponding image for each trial
        if face=='happy':
            curr_face = faces[0]
        elif face=='angry':
            curr_face = faces[1]
        stim_image = ImageStim(win, curr_face)
        stim_image.size *= 0.5
        stim_image.draw()
        win.flip()
        
        # checking if space is pressed within the response window for each trial
        kb_pb = Keyboard()
        clock_pb = Clock()
        pressed = False
        rt = None
        while clock_pb.getTime() < RESP_WINDOW:
            check_escape()
            keys = kb_pb.getKeys(keyList=[RESP_KEY])
            if keys:
                rt = clock_pb.getTime()
                pressed = True
                break
        
        # determine whether the response was correct or incorrect
        go_face = block["go_face"]
        no_go_face = "happy" if go_face=="angry" else "angry"
        if pressed and face == go_face:
            msg = 'Correct'
        elif pressed and face == no_go_face:
            msg = 'Incorrect'
        elif not pressed and face == no_go_face:
            msg = 'Correct'
        else:
            msg = 'Incorrect'
            
        # displaying feedback message
        clock_fb = Clock()
        while clock_fb.getTime() < FEEDBACK_DUR: 
            check_escape()
            feedback = TextStim(win,text=msg, pos=(0, 0)).draw()
            win.flip()
        
        #adding to output csv file
        cond = f"{go_face}_go"
        actual_resp = 1 if pressed else 0
        trial_list = ['practice', 'angry_go_first', cond, face, actual_resp, rt, msg]
        output_df.loc[trial_index, ['phase','conditions_order','condition','curr_face','actual_resp','rt','correct']] = trial_list
        output_df.to_csv(f"emotional_go_nogo_{exp_info['participant_id']}.csv")
        
        trial_index += 1
    
    # Display end text until enter is pressed
    instruct_btw = TextStim(win, text=block["end_text"], pos=(0,0), height=0.085).draw()
    win.flip()
    kb_btw = Keyboard()
    while True:
        check_escape()
        keys = kb_btw.getKeys(keyList=[CONTINUE_KEY])
        if keys:
            break

# --------------------------------------------------------------- Trial Blocks

# Instructions
instruct_AH="""
In this experiment, you will see emotional faces (either happy or angry). 

You will respond to the Angry faces with the spacebar key. 

You will not be responding to the Happy faces (Do Not press any key). 

(Press ‘enter’ to start the experiment!)
 """
instruct_HA="""
In this experiment, you will see emotional faces (either happy or angry). 

You will respond to the Happy faces with the spacebar key. 

You will not be responding to the Angry faces (Do Not press any key). 

(Press ‘enter’ to start the experiment!)
 """
 
# Importing trials
trial_conditions = pd.read_csv('trial_conditions.csv')
 
# counterbalancing against participant_id
pid = exp_info['participant_id']

# handlling non-numerical participant_id
try: 
    pid = int(pid)
except ValueError:
    pid = 0
if pid % 2 == 0:
    conditions_order = ["angry_go","happy_go"]
else: 
    conditions_order = ["happy_go","angry_go"]

instruct = {"angry_go": instruct_AH, "happy_go": instruct_HA}

# start each block according to conditions order
for cond in conditions_order: 
    # show instructions and start trials when return is pressed
    TextStim(win, text=instruct[cond], alignText='left', height=0.085).draw()
    win.flip()

    kb2 = Keyboard()
    while True:
        check_escape()
        keys = kb2.getKeys(keyList=CONTINUE_KEY)
        if keys:
            break
    
    # filter for relevant trials and randomizing trials within block
    trials = trial_conditions[(trial_conditions["condition"]==cond)]
    trials_shuffled = trials.sample(frac=1, ignore_index=True)
    
    # displaying fixation cross and facial stimuli for the trial
    for index, row in trials_shuffled.iterrows():
        iti = random.uniform(ITI_MIN, ITI_MAX)
        ITI_clock = Clock()
        while ITI_clock.getTime() < iti:
            check_escape()
            cross.draw()
            win.flip()
        image_trial = ImageStim(win, row["image"])
        image_trial.size *= 0.5
        image_trial.draw()
        win.flip()
        
        # check to see if space is pressed for the trial within response window
        kb_tb = Keyboard()
        clock_tb = Clock()
        pressed = False
        rt = None
        while clock_tb.getTime() < RESP_WINDOW:
            check_escape()
            keys = kb_tb.getKeys(keyList=[RESP_KEY])
            if keys:
                pressed = True
                rt = clock_tb.getTime()
                break
        
        # determine if result for the trial was correct or incorrect
        go_face = row["go_face"]
        no_go_face = "happy" if go_face=="angry" else "angry"
        curr_face = row["trial"]
        if pressed and curr_face == go_face: 
            result = "Correct"
        elif pressed and curr_face == no_go_face:
            result = "Incorrect"
        elif not pressed and curr_face == no_go_face: 
            result = "Correct"
        else: 
            result = "Incorrect"
        
        #adding to output csv file
        order = "angry_go_first" if conditions_order[0]=="angry_go" else "happy_go_first"
        actual_resp = 1 if pressed else 0
        trial_list = ['main',order,cond,curr_face,actual_resp,rt,result]
        output_df.loc[trial_index, ['phase','conditions_order','condition','curr_face','actual_resp','rt','correct']] = trial_list
        output_df.to_csv(filename, index=False)
        
        trial_index += 1

# displaying end message and exits when return is pressed
TextStim(win, text="End of experiment.\n\nThank you for your time!\n\nPress 'enter' to exit.",
         height=0.085).draw()
win.flip()
kb_end = Keyboard()
while True:
    check_escape()
    keys = kb_end.getKeys(keyList=[CONTINUE_KEY])
    if keys:
        break

win.close()
quit()