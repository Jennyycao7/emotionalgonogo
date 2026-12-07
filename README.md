# Emotional Go-No Go Task

The following repository is a complete experimental task examining cognitive control, specifically the ability to withhold a prepotent behavioral response, and whether different emotional faces (happy or angry faces in our experiment) improve, decline, or have no effect on the ability to respond to and withhold from different stimuli. 

## The Emotional Go-No Go Task

The Emotional Go-No Go task has been commonly used to study how emotions impacts response inhibition and attention. For example, it has been used to study the developmental trajectory of people's ability to maintain cognitive control and consequently ability to emotionally regulate in the face of potentially interfering emotional stimuli. 

The basic idea is participants will respond to some stimuli (go faces) and withhold responses to others (no-go faces). Traditionally there is one go face and more than one no-go faces, with each facial emotion rotating as the go face. However for simplicity sake there are only 2 facial emotions present as stimulus in our experiment. 

## Emotions and Cognitive Control

Research on emotions and cognitive control suggests that negative faces (ie. angry) activates the amygdala more compared to neutral or positive faces because negative faces like anger signal danger. The ventrolateral prefrontal cortex then steps in to modulate the amygdala's threat response (Monk et al., 2008). That influences cognitive processing negatively as less cognitive resources are available, resulting in higher reaction time and judgement errors (Nomura et al., 2004). They also found that happy faces produce more commission errors when they are no-go conditions, as they have a positive valence and promote approach instead of inhibition (Mirabella & Montalti, 2025). Some clinical groups also show less ability to inhibit than controls. 

## Project Overview

This experiment uses an emotional go-no go task to determine whether positive and negative valanced emotional faces (happy and angry respectively) affects i) commission errors - responding when you should have withheld, main measure of inhibitory control, ii) omission errors - failing to respond to a go stimulus, a measure of attention, and iii) reaction time - speed of correctly responded go trials, a measure of emotional bias. 

It is intended for use with a within-subject design, comparing performance for different facial expressions. Between-subjects analysis can also be used to explore a more general effect of facial expressions on cognitive control. The experiment can address differences in inhibitory control and attention in healthy controls, or, for future clinical relevance

## Hypothesis

- H1: Participants will show more commission errors for happy_no_go than angry_no_go blocks
- H2: Participants will show more omission errors for angry_go than happy_go blocks
- H3: Reaction time will be higher for angry_go blocks than happy_go blocks

## Experimental Designs

### Variables

#### Independent Variables

- Facial expression chosen for go and no-go (happy vs angry)
- Trial type (go vs no-go)

#### Dependent Variables

- Reaction time (for correct go trials)
- Go trials accuracy rate (%) - which can be used to measure omission errors
- No-Go trials accuracy rate (%) - which can be used to measure commission errors

## Experimental Blocks

- Participants will complete 2 practice blocks with 4 trials each (1 go, 3 no-go), with rotating facial expressions as go face
- They will then complete 2 counter-balanced main trial blocks with 20 trials each (16 go, 4 no-go)

## Parameters 

ITI_MIN = 0.5 

ITI_MAX = 1.0 

RESP_WINDOW = 1.5

FEEDBACK_DUR = 1.0 

RESP_KEY = 'space' 

CONTINUE_KEY = 'return' 

QUIT_KEY = 'escape' 

## Parameters Customization 

### ITI_MIN and ITI_MAX

Affects how long the fixation cross stays on the window screen. ITI is a randomized float selected from a uniform distribution between ITI_MIN and ITI_MAX 

### RESP_WINDOW

Determines how long the participant has to press the response key for each trial for it to register. No response key pressed is also possible

### FEEDBACK_DUR

Determines how long the feedback screen is shown where applicable

### RESP_KEY, CONTINUE_KEY, QUIT_KEY

The various keys corresponding to recording a response to a trial, advancing across blocks, and quitting from the experiment respectively

## Task design

- **No. of blocks and trials:** 2 practice blocks with 4 trials each, 2 trial blocks with 20 trials each
- **Conditions:** happy_go, angry_go
- **Response keys:** 'space' to indicate go, 'return' to enter next block
- **Trial sequence:** fixation (random float btw ITI_MIN and ITI_MAX) -> stimulus (displayed for a maximum duration of RESP_WINDOW, or when response key is pressed) -> response (time taken for response key to be pressed within RESP_WINDOW, or RESP_WINDOW if no response key pressed)

Sample trial illustration: 
<img width="1196" height="800" alt="image" src="https://github.com/user-attachments/assets/57eec5a3-f0a5-43fc-8714-ce8fea52ace3" />

## Installations

- PsychoPy v2026.2.3
- Python v3.11.9
- For experiment: `pip install psychopy pandas`
- For analysis: `pip install pandas numpy seaborn matplotlib`

## Running the Experiment

1. Download the code emotionalgonogo.py found in the emotionalgonogo/experiment file path
2. Download the trial list trial_conditions.csv found in the emotionalgonogo/experiment file path
3. Download the 2 stimuli images happy.png and angry.png in found in the emotionalgonogo/experiment/stimuli file path
5. Save all the above in the same project directory
6. Download emotionalgonogo/experiment_requirements.txt and install all packages with pip install -r experiment_requirements.txt
7. Open PsychoPy coder
8. Navigate to the project directory and open emotionalgonogo.py
9. Run the code
10. Enter participant information (ID, Session number, Age, Gender) in the dialog box that appears
11. Follow the on-screen instructions

## During the Experiment

- **Spacebar:** Press to indicate the facial expression in the trial matches the go face
- **No response:** Indicates the facial expression in the trial matches the no-go face

## Output csv file

What each column means: 

<img width="401" height="287" alt="image" src="https://github.com/user-attachments/assets/5386c46a-e8ba-4576-9a67-6f8a7af239b8" />


Here is an example of the CSV for each participant:

<img width="640" height="749" alt="image" src="https://github.com/user-attachments/assets/512a61b2-d1a8-4f1e-ae7a-a106ac59a26f" />

## Analysis

### How to run analysis: 

1. Download the analysis file CCPX4199_final.ipynb found in the emotionalgonogo/analysis file path
2. Download the sample output emotional_go_nogo_2.csv found in the emotionalgonogo/data file path
3. Download emotionalgonogo/analysis_requirements.txt and install all packages with pip install -r analysis_requirements.txt
4. Open Colab. Go to colab.research.google.com and sign in
5. Open the notebook. Choose File > Upload notebook and select CCPX4199_final.ipynb
6. Run the cells. Run one cell, or run everything in order with Runtime > Run all.
7. At the second cell, you will be prompted to upload a file. Upload emotional_go_nogo_2.csv

### Data visualization 

The following can be analyzed from data within or across blocks and trials:

- **Accuracy:** Hit rate, commission error, correct rejections, omission error
- **RT:** Response time for hits and false alarms
- **Emotional effect:** Compare all data between conditions (happy or angry as go condition)

For our experiment, we summarised go trials accuracy (%), no-go trials accuracy (%), and mean rt and standard deviation of rt of correct go trials. We also visualised 2 graphs: a bar chart showing accuracy (%) of go and no-go trials by condition (happy_go or angry_go), and a violin plot showing the distribution of reaction times (s) of correct go trials by condition 

<img width="678" height="475" alt="Screenshot 2026-12-05 at 10 58 41 AM" src="https://github.com/user-attachments/assets/096725fb-5fbe-40b9-b3dd-d5ea2d0069ff" /> 

Interpretation of bar chart: 

From the bar graph, go accuracy (%) was slightly higher when happy faces were the go cue than when angry faces were (100% vs ~94%), indicating more omission errors for angry_go. This is consistent with H2, but with so few trials the difference may reflect only one or two missed trials. No-go accuracy (%) was lower when happy faces were the no-go cue than when angry faces were (50% vs 75%), indicating more commission errors for happy faces. This is consistent with H1.


<img width="626" height="457" alt="image" src="https://github.com/user-attachments/assets/bc98b14e-e4f0-46f6-893e-2798382e7a4a" />

Interpretation of violin plot: 

From the violin plot, the median reaction time on correct go trials was lower for angry_go than for happy_go, and the 25th to 75th percentile range was also lower. This does not support H3. Reaction times has more spread for happy_go, as shown by its wider interquartile range. These patterns come from a small number of trials and should be treated as preliminary.

## References

Monk, C. S., Telzer, E. H., Mogg, K., Bradley, B. P., Mai, X., Louro, H. M., Chen, G., McClure-Tone, E. B., Ernst, M., & Pine, D. S. (2008). Amygdala and ventrolateral prefrontal cortex activation to masked angry faces in children and adolescents with generalized anxiety disorder. Archives of general psychiatry, 65(5), 568–576. https://doi.org/10.1001/archpsyc.65.5.568

Nomura, M., Ohira, H., Haneda, K., Iidaka, T., Sadato, N., Okada, T., & Yonekura, Y. (2004). Functional association of the amygdala and ventral prefrontal cortex during cognitive evaluation of facial expressions primed by masked angry faces: an event-related fMRI study. NeuroImage, 21(1), 352–363. https://doi.org/10.1016/j.neuroimage.2003.09.021

Mirabella, G., & Montalti, M. (2025). When do facial emotions impact inhibitory control and response readiness? A gateway to understanding emotion processing. Neuroscience & Biobehavioral Reviews, 176, Article 106289. https://doi.org/10.1016/j.neubiorev.2025.106289

## Have fun with the experiment!
