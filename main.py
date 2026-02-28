#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2024.2.4),
    on February 27, 2026, at 15:55
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
prefs.hardware['audioLib'] = 'ptb'
prefs.hardware['audioLatencyMode'] = '3'
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (NOT_STARTED, STARTED, PLAYING, PAUSED,
                                STOPPED, FINISHED, PRESSED, RELEASED, FOREVER, priority)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

# Run 'Before Experiment' code from Create_Sequences
# Global counters to track usage of each digit separately for target and lure trials
target_digit_usage_counter1 = {i: 0 for i in range(20)}  # Tracks usage for target digits
lure_digit_usage_counter1 = {i: 0 for i in range(20)}  # Tracks usage for lure digits
position_usage_counter1 = {position: {i: 0 for i in range(20)} for position in range(4)}
trials_list1 = []
test_list1 = []
def initialize_digit_deck():
    digits = list(range(20))
    shuffle(digits)
    return digits
def get_next_digit(deck):
    """Ensures digits cycle through 0-9 randomly before repeating."""
    if not deck:
        deck.extend(initialize_digit_deck())
    shuffle(deck)
    return deck.pop()
def get_least_used_digit(available_digits, usage_counter):
    """Returns the digit that has been used the least based on the usage counter."""
    min_usage = min(usage_counter[d] for d in available_digits)  # Find the minimum usage for available digits
    least_used_digits = [digit for digit in available_digits if usage_counter[digit] == min_usage]
    return randchoice(least_used_digits)  # Randomly select from the least used digits
target_deck1 = initialize_digit_deck()
lure_deck1 = initialize_digit_deck()
x1 = 1
for i in range(144):
    CorrectAnswer = (i % 2) + 1
    study_digits = [None] * 4
    if CorrectAnswer == 2:
        target_position = (x1 % 4)
        x1 += 1
        TestItem = None
        while study_digits[target_position] is None:
            initial_test_item = get_next_digit(target_deck1)
            if position_usage_counter1[target_position][initial_test_item] < 1:
                study_digits[target_position] = initial_test_item
                position_usage_counter1[target_position][initial_test_item] += 1
                TestItem = initial_test_item
        available_digits = [d for d in range(20) if d != TestItem]
        shuffle(available_digits)
        for j in range(4):
            if study_digits[j] is None:
                selected_digit = get_least_used_digit(available_digits, target_digit_usage_counter1)
                study_digits[j] = selected_digit
                target_digit_usage_counter1[selected_digit] += 1
                available_digits.remove(selected_digit)
    if CorrectAnswer == 1: 
        TestItem = get_next_digit(lure_deck1)
        available_digits = [d for d in range(20) if d != TestItem]
        shuffle(available_digits)
        for k in range(4):
            if study_digits[k] is None:
                selected_digit = get_least_used_digit(available_digits, lure_digit_usage_counter1)
                study_digits[k] = selected_digit
                lure_digit_usage_counter1[selected_digit] += 1
                available_digits.remove(selected_digit)
    trials_list1.append(study_digits)
    test_list1.append(TestItem)
combined1 = list(zip(trials_list1, test_list1))
shuffle(combined1)
trials_list1, test_list1 = zip(*combined1)
# Run 'Before Experiment' code from Create_Sequences_2
# Global counters to track usage of each digit separately for target and lure trials
target_digit_usage_counter2 = {i: 0 for i in range(20)}  # Tracks usage for target digits
lure_digit_usage_counter2 = {i: 0 for i in range(20)}  # Tracks usage for lure digits
position_usage_counter2 = {position: {i: 0 for i in range(20)} for position in range(4)}
trials_list2 = []
test_list2 = []
def initialize_digit_deck():
    digits = list(range(20))
    shuffle(digits)
    return digits
def get_next_digit(deck):
    """Ensures digits cycle through 0-9 randomly before repeating."""
    if not deck:
        deck.extend(initialize_digit_deck())
    shuffle(deck)
    return deck.pop()
def get_least_used_digit(available_digits, usage_counter):
    """Returns the digit that has been used the least based on the usage counter."""
    min_usage = min(usage_counter[d] for d in available_digits)  # Find the minimum usage for available digits
    least_used_digits = [digit for digit in available_digits if usage_counter[digit] == min_usage]
    return randchoice(least_used_digits)  # Randomly select from the least used digits
target_deck2 = initialize_digit_deck()
lure_deck2 = initialize_digit_deck()
x2 = 1
for i in range(144):
    CorrectAnswer = (i % 2) + 1
    study_digits = [None] * 4
    if CorrectAnswer == 2:
        target_position = (x2 % 4)
        x2 += 1
        TestItem = None
        while study_digits[target_position] is None:
            initial_test_item = get_next_digit(target_deck2)
            if position_usage_counter2[target_position][initial_test_item] < 1:
                study_digits[target_position] = initial_test_item
                position_usage_counter2[target_position][initial_test_item] += 1
                TestItem = initial_test_item
        available_digits = [d for d in range(20) if d != TestItem]
        shuffle(available_digits)
        for j in range(4):
            if study_digits[j] is None:
                selected_digit = get_least_used_digit(available_digits, target_digit_usage_counter2)
                study_digits[j] = selected_digit
                target_digit_usage_counter2[selected_digit] += 1
                available_digits.remove(selected_digit)
    if CorrectAnswer == 1: 
        TestItem = get_next_digit(lure_deck2)
        available_digits = [d for d in range(20) if d != TestItem]
        shuffle(available_digits)
        for k in range(4):
            if study_digits[k] is None:
                selected_digit = get_least_used_digit(available_digits, lure_digit_usage_counter2)
                study_digits[k] = selected_digit
                lure_digit_usage_counter2[selected_digit] += 1
                available_digits.remove(selected_digit)
    trials_list2.append(study_digits)
    test_list2.append(TestItem)
combined2 = list(zip(trials_list2, test_list2))
shuffle(combined2)
trials_list2, test_list2 = zip(*combined2)
# Run 'Before Experiment' code from Create_Sequences_3
# Global counters to track usage of each digit separately for target and lure trials
target_digit_usage_counter3 = {i: 0 for i in range(20)}  # Tracks usage for target digits
lure_digit_usage_counter3 = {i: 0 for i in range(20)}  # Tracks usage for lure digits
position_usage_counter3 = {position: {i: 0 for i in range(20)} for position in range(4)}
trials_list3 = []
test_list3 = []
def initialize_digit_deck():
    digits = list(range(20))
    shuffle(digits)
    return digits
def get_next_digit(deck):
    """Ensures digits cycle through 0-9 randomly before repeating."""
    if not deck:
        deck.extend(initialize_digit_deck())
    shuffle(deck)
    return deck.pop()
def get_least_used_digit(available_digits, usage_counter):
    """Returns the digit that has been used the least based on the usage counter."""
    min_usage = min(usage_counter[d] for d in available_digits)  # Find the minimum usage for available digits
    least_used_digits = [digit for digit in available_digits if usage_counter[digit] == min_usage]
    return randchoice(least_used_digits)  # Randomly select from the least used digits
target_deck3 = initialize_digit_deck()
lure_deck3 = initialize_digit_deck()
x3 = 1
for i in range(144):
    CorrectAnswer = (i % 2) + 1
    study_digits = [None] * 4
    if CorrectAnswer == 2:
        target_position = (x3 % 4)
        x3 += 1
        TestItem = None
        while study_digits[target_position] is None:
            initial_test_item = get_next_digit(target_deck3)
            if position_usage_counter3[target_position][initial_test_item] < 1:
                study_digits[target_position] = initial_test_item
                position_usage_counter3[target_position][initial_test_item] += 1
                TestItem = initial_test_item
        available_digits = [d for d in range(20) if d != TestItem]
        shuffle(available_digits)
        for j in range(4):
            if study_digits[j] is None:
                selected_digit = get_least_used_digit(available_digits, target_digit_usage_counter3)
                study_digits[j] = selected_digit
                target_digit_usage_counter3[selected_digit] += 1
                available_digits.remove(selected_digit)
    if CorrectAnswer == 1: 
        TestItem = get_next_digit(lure_deck3)
        available_digits = [d for d in range(20) if d != TestItem]
        shuffle(available_digits)
        for k in range(4):
            if study_digits[k] is None:
                selected_digit = get_least_used_digit(available_digits, lure_digit_usage_counter3)
                study_digits[k] = selected_digit
                lure_digit_usage_counter3[selected_digit] += 1
                available_digits.remove(selected_digit)
    trials_list3.append(study_digits)
    test_list3.append(TestItem)
combined3 = list(zip(trials_list3, test_list3))
shuffle(combined3)
trials_list3, test_list3 = zip(*combined3)
# Run 'Before Experiment' code from Create_Sequences_4
# Global counters to track usage of each digit separately for target and lure trials
target_digit_usage_counter4 = {i: 0 for i in range(20)}  # Tracks usage for target digits
lure_digit_usage_counter4 = {i: 0 for i in range(20)}  # Tracks usage for lure digits
position_usage_counter4 = {position: {i: 0 for i in range(20)} for position in range(4)}
trials_list4 = []
test_list4 = []
def initialize_digit_deck():
    digits = list(range(20))
    shuffle(digits)
    return digits
def get_next_digit(deck):
    """Ensures digits cycle through 0-9 randomly before repeating."""
    if not deck:
        deck.extend(initialize_digit_deck())
    shuffle(deck)
    return deck.pop()
def get_least_used_digit(available_digits, usage_counter):
    """Returns the digit that has been used the least based on the usage counter."""
    min_usage = min(usage_counter[d] for d in available_digits)  # Find the minimum usage for available digits
    least_used_digits = [digit for digit in available_digits if usage_counter[digit] == min_usage]
    return randchoice(least_used_digits)  # Randomly select from the least used digits
target_deck4 = initialize_digit_deck()
lure_deck4 = initialize_digit_deck()
x4 = 1
for i in range(144):
    CorrectAnswer = (i % 2) + 1
    study_digits = [None] * 4
    if CorrectAnswer == 2:
        target_position = (x4 % 4)
        x4 += 1
        TestItem = None
        while study_digits[target_position] is None:
            initial_test_item = get_next_digit(target_deck4)
            if position_usage_counter4[target_position][initial_test_item] < 1:
                study_digits[target_position] = initial_test_item
                position_usage_counter4[target_position][initial_test_item] += 1
                TestItem = initial_test_item
        available_digits = [d for d in range(20) if d != TestItem]
        shuffle(available_digits)
        for j in range(4):
            if study_digits[j] is None:
                selected_digit = get_least_used_digit(available_digits, target_digit_usage_counter4)
                study_digits[j] = selected_digit
                target_digit_usage_counter4[selected_digit] += 1
                available_digits.remove(selected_digit)
    if CorrectAnswer == 1: 
        TestItem = get_next_digit(lure_deck4)
        available_digits = [d for d in range(20) if d != TestItem]
        shuffle(available_digits)
        for k in range(4):
            if study_digits[k] is None:
                selected_digit = get_least_used_digit(available_digits, lure_digit_usage_counter4)
                study_digits[k] = selected_digit
                lure_digit_usage_counter4[selected_digit] += 1
                available_digits.remove(selected_digit)
    trials_list4.append(study_digits)
    test_list4.append(TestItem)
combined4 = list(zip(trials_list4, test_list4))
shuffle(combined4)
trials_list4, test_list4 = zip(*combined4)
# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2024.2.4'
expName = 'testing'  # from the Builder filename that created this script
# information about this experiment
expInfo = {
    'participant': '',
    'session': '001',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = [1920, 1080]
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s_%s' % (expInfo['participant'], expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version='',
        extraInfo=expInfo, runtimeInfo=None,
        originPath='C:\\Users\\Elisabeth\\Desktop\\LSRD Left Same Right Different\\testing.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('data')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=False, allowStencil=False,
            monitor='testMonitor', color='0.0039, 0.0039, 0.0039', colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units=None,
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = '0.0039, 0.0039, 0.0039'
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = None
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    # show a visual indicator if we're in piloting mode
    if PILOTING and prefs.piloting['showPilotingIndicator']:
        win.showPilotingIndicator()
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    if deviceManager.getDevice('start') is None:
        # initialise start
        start = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='start',
        )
    if deviceManager.getDevice('key_resp') is None:
        # initialise key_resp
        key_resp = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp',
        )
    if deviceManager.getDevice('key_resp_10') is None:
        # initialise key_resp_10
        key_resp_10 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp_10',
        )
    if deviceManager.getDevice('key_resp_6') is None:
        # initialise key_resp_6
        key_resp_6 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp_6',
        )
    if deviceManager.getDevice('key_resp_2') is None:
        # initialise key_resp_2
        key_resp_2 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp_2',
        )
    if deviceManager.getDevice('key_resp_4') is None:
        # initialise key_resp_4
        key_resp_4 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp_4',
        )
    if deviceManager.getDevice('key_resp_7') is None:
        # initialise key_resp_7
        key_resp_7 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp_7',
        )
    if deviceManager.getDevice('key_resp_8') is None:
        # initialise key_resp_8
        key_resp_8 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp_8',
        )
    if deviceManager.getDevice('key_resp_9') is None:
        # initialise key_resp_9
        key_resp_9 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp_9',
        )
    if deviceManager.getDevice('key_resp_5') is None:
        # initialise key_resp_5
        key_resp_5 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp_5',
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], playbackComponents=[]):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    playbackComponents : list, tuple
        List of any components with a `pause` method which need to be paused.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    for comp in playbackComponents:
        comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    for comp in playbackComponents:
        comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "wait_for_t" ---
    wait = visual.TextStim(win=win, name='wait',
        text='Wait for start\nExperimenter: \n\nThis condition is currently labeled 1 = SAME\n 2 =DIFFERENT Be sure this is the correct condition for the subject.\n \nAfter the subject is capped and impedances are checked,\npress 1 to start and display instructions to the subject',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    start = keyboard.Keyboard(deviceName='start')
    
    # --- Initialize components for Routine "instruct_practice" ---
    text = visual.TextStim(win=win, name='text',
        text='You will see a 4-character study string,  followed by a single character test item. You need to decide whether that single item was present in the study string or not. \n\nIf the test character was THE SAME AS ONE in the study string, then press the 1 key.  \n                                 SAME = 1\n\nIf the test characther was DIFFERENT from those in the string, press the 2 key.\n\n                               DIFFERENT =2\n\nWhen you are sure you understand this, press the 1 to start. ',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from code_1
    timerStarted = False
    key_resp = keyboard.Keyboard(deviceName='key_resp')
    
    # --- Initialize components for Routine "fixation" ---
    fixa = visual.TextStim(win=win, name='fixa',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "prac_stud" ---
    text_37 = visual.TextStim(win=win, name='text_37',
        text='',
        font='Arial',
        pos=(-0.3, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    text_38 = visual.TextStim(win=win, name='text_38',
        text='',
        font='Arial',
        pos=(-0.1, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    text_39 = visual.TextStim(win=win, name='text_39',
        text='',
        font='Arial',
        pos=(0.1, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    text_40 = visual.TextStim(win=win, name='text_40',
        text='',
        font='Arial',
        pos=(0.3, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    polygon1_5 = visual.ShapeStim(
        win=win, name='polygon1_5',
        size=(0.05, 0.05), vertices='circle',
        ori=0.0, pos=(-0.8,-0.7), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='black', fillColor='black',
        opacity=0.3, depth=-5.0, interpolate=True)
    
    # --- Initialize components for Routine "fixation" ---
    fixa = visual.TextStim(win=win, name='fixa',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "prac_tes" ---
    text_41 = visual.TextStim(win=win, name='text_41',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    key_resp_10 = keyboard.Keyboard(deviceName='key_resp_10')
    polygon2_5 = visual.ShapeStim(
        win=win, name='polygon2_5',
        size=(0.05, 0.05), vertices='circle',
        ori=0.0, pos=(-0.8,-0.7), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor=None, fillColor='white',
        opacity=None, depth=-4.0, interpolate=True)
    
    # --- Initialize components for Routine "FEEDBACK" ---
    fb = visual.TextStim(win=win, name='fb',
        text='',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "Instruc_Main" ---
    text_21 = visual.TextStim(win=win, name='text_21',
        text='You will see a 4-character study string, such as  "A B C D" followed by a test item, such as "C". \n\nIf the letter was the SAME as one in the study string, then press the 1.\n\n                                              Same =1\n  \nIf it was DIFFERENT, press 2. You will not receive feedback on these trials.\n\n                                             Different=2\n\nWhen you are sure you understand this, press the 1 to start. ',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from code_7
    timerStarted = False
    key_resp_6 = keyboard.Keyboard(deviceName='key_resp_6')
    
    # --- Initialize components for Routine "fixation" ---
    fixa = visual.TextStim(win=win, name='fixa',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "stud" ---
    text_2 = visual.TextStim(win=win, name='text_2',
        text='',
        font='Arial',
        pos=(-0.3, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    text_3 = visual.TextStim(win=win, name='text_3',
        text='',
        font='Arial',
        pos=(-0.1, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    text_5 = visual.TextStim(win=win, name='text_5',
        text='',
        font='Arial',
        pos=(0.1, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    text_6 = visual.TextStim(win=win, name='text_6',
        text='',
        font='Arial',
        pos=(0.3, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-4.0);
    polygon_study_trial_1 = visual.ShapeStim(
        win=win, name='polygon_study_trial_1',
        size=(0.05, 0.05), vertices='circle',
        ori=0.0, pos=(-0.8, -0.7), draggable=False, anchor='bottom-left',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='black', fillColor=[-1.0000, -1.0000, -1.0000],
        opacity=1.0, depth=-6.0, interpolate=True)
    
    # --- Initialize components for Routine "fixation" ---
    fixa = visual.TextStim(win=win, name='fixa',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "tes" ---
    text_4 = visual.TextStim(win=win, name='text_4',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    key_resp_2 = keyboard.Keyboard(deviceName='key_resp_2')
    polygon2 = visual.ShapeStim(
        win=win, name='polygon2',
        size=(0.05, 0.05), vertices='circle',
        ori=0.0, pos=(-0.8,-0.7), draggable=False, anchor='bottom-left',
        lineWidth=1.0,
        colorSpace='rgb', lineColor=None, fillColor='white',
        opacity=None, depth=-5.0, interpolate=True)
    
    # --- Initialize components for Routine "black" ---
    text_20 = visual.TextStim(win=win, name='text_20',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color=[-1.0000, -1.0000, -1.0000], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "break_now" ---
    text_7 = visual.TextStim(win=win, name='text_7',
        text='Break\n10 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    text_8 = visual.TextStim(win=win, name='text_8',
        text='Break\n9 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    text_9 = visual.TextStim(win=win, name='text_9',
        text='Break\n8 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    text_10 = visual.TextStim(win=win, name='text_10',
        text='Break\n7 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    text_11 = visual.TextStim(win=win, name='text_11',
        text='Break\n6 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-4.0);
    text_12 = visual.TextStim(win=win, name='text_12',
        text='Break \n5 seconds left\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-5.0);
    text_13 = visual.TextStim(win=win, name='text_13',
        text='Break\n4 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-7.0);
    text_14 = visual.TextStim(win=win, name='text_14',
        text='Break\n3 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-8.0);
    text_15 = visual.TextStim(win=win, name='text_15',
        text='Break\n2 seconds left\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-9.0);
    text_16 = visual.TextStim(win=win, name='text_16',
        text='Break\n1 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-10.0);
    
    # --- Initialize components for Routine "Rest" ---
    text_18 = visual.TextStim(win=win, name='text_18',
        text='Take a longer pause to rest your eyes and flex your fingers.\n\nWhen you are ready for the next block of trials, press the 1 to start. ',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from code_5
    timerStarted = False
    key_resp_4 = keyboard.Keyboard(deviceName='key_resp_4')
    
    # --- Initialize components for Routine "Instruc_Main" ---
    text_21 = visual.TextStim(win=win, name='text_21',
        text='You will see a 4-character study string, such as  "A B C D" followed by a test item, such as "C". \n\nIf the letter was the SAME as one in the study string, then press the 1.\n\n                                              Same =1\n  \nIf it was DIFFERENT, press 2. You will not receive feedback on these trials.\n\n                                             Different=2\n\nWhen you are sure you understand this, press the 1 to start. ',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from code_7
    timerStarted = False
    key_resp_6 = keyboard.Keyboard(deviceName='key_resp_6')
    
    # --- Initialize components for Routine "fixation" ---
    fixa = visual.TextStim(win=win, name='fixa',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "stud_2" ---
    studystr_1 = visual.TextStim(win=win, name='studystr_1',
        text='',
        font='Arial',
        pos=(-0.3, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    studystr_2 = visual.TextStim(win=win, name='studystr_2',
        text='',
        font='Arial',
        pos=(-0.1, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    studystr_3 = visual.TextStim(win=win, name='studystr_3',
        text='',
        font='Arial',
        pos=(0.1, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    studystr_4 = visual.TextStim(win=win, name='studystr_4',
        text='',
        font='Arial',
        pos=(0.3, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-4.0);
    polygon_study_trial_2 = visual.ShapeStim(
        win=win, name='polygon_study_trial_2',
        size=(0.05, 0.05), vertices='circle',
        ori=0.0, pos=(-0.8, -0.7), draggable=False, anchor='bottom-left',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='black', fillColor=[-1.0000, -1.0000, -1.0000],
        opacity=1.0, depth=-6.0, interpolate=True)
    
    # --- Initialize components for Routine "fixation" ---
    fixa = visual.TextStim(win=win, name='fixa',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "tes_2" ---
    text_34 = visual.TextStim(win=win, name='text_34',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    key_resp_7 = keyboard.Keyboard(deviceName='key_resp_7')
    polygon_probe = visual.ShapeStim(
        win=win, name='polygon_probe',
        size=(0.05, 0.05), vertices='circle',
        ori=0.0, pos=(-0.8,-0.7), draggable=False, anchor='bottom-left',
        lineWidth=1.0,
        colorSpace='rgb', lineColor=None, fillColor='white',
        opacity=None, depth=-5.0, interpolate=True)
    
    # --- Initialize components for Routine "black" ---
    text_20 = visual.TextStim(win=win, name='text_20',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color=[-1.0000, -1.0000, -1.0000], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "break_now" ---
    text_7 = visual.TextStim(win=win, name='text_7',
        text='Break\n10 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    text_8 = visual.TextStim(win=win, name='text_8',
        text='Break\n9 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    text_9 = visual.TextStim(win=win, name='text_9',
        text='Break\n8 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    text_10 = visual.TextStim(win=win, name='text_10',
        text='Break\n7 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    text_11 = visual.TextStim(win=win, name='text_11',
        text='Break\n6 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-4.0);
    text_12 = visual.TextStim(win=win, name='text_12',
        text='Break \n5 seconds left\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-5.0);
    text_13 = visual.TextStim(win=win, name='text_13',
        text='Break\n4 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-7.0);
    text_14 = visual.TextStim(win=win, name='text_14',
        text='Break\n3 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-8.0);
    text_15 = visual.TextStim(win=win, name='text_15',
        text='Break\n2 seconds left\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-9.0);
    text_16 = visual.TextStim(win=win, name='text_16',
        text='Break\n1 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-10.0);
    
    # --- Initialize components for Routine "Rest" ---
    text_18 = visual.TextStim(win=win, name='text_18',
        text='Take a longer pause to rest your eyes and flex your fingers.\n\nWhen you are ready for the next block of trials, press the 1 to start. ',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from code_5
    timerStarted = False
    key_resp_4 = keyboard.Keyboard(deviceName='key_resp_4')
    
    # --- Initialize components for Routine "Instruc_Main" ---
    text_21 = visual.TextStim(win=win, name='text_21',
        text='You will see a 4-character study string, such as  "A B C D" followed by a test item, such as "C". \n\nIf the letter was the SAME as one in the study string, then press the 1.\n\n                                              Same =1\n  \nIf it was DIFFERENT, press 2. You will not receive feedback on these trials.\n\n                                             Different=2\n\nWhen you are sure you understand this, press the 1 to start. ',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from code_7
    timerStarted = False
    key_resp_6 = keyboard.Keyboard(deviceName='key_resp_6')
    
    # --- Initialize components for Routine "fixation" ---
    fixa = visual.TextStim(win=win, name='fixa',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "stud_3" ---
    text_26 = visual.TextStim(win=win, name='text_26',
        text='',
        font='Arial',
        pos=(-0.3, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    text_27 = visual.TextStim(win=win, name='text_27',
        text='',
        font='Arial',
        pos=(-0.1, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    text_28 = visual.TextStim(win=win, name='text_28',
        text='',
        font='Arial',
        pos=(0.1, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    text_29 = visual.TextStim(win=win, name='text_29',
        text='',
        font='Arial',
        pos=(0.3, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-4.0);
    polygon_study_trial_3 = visual.ShapeStim(
        win=win, name='polygon_study_trial_3',
        size=(0.05, 0.05), vertices='circle',
        ori=0.0, pos=(-0.8, -0.7), draggable=False, anchor='bottom-left',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='black', fillColor=[-1.0000, -1.0000, -1.0000],
        opacity=1.0, depth=-6.0, interpolate=True)
    
    # --- Initialize components for Routine "fixation" ---
    fixa = visual.TextStim(win=win, name='fixa',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "tes_3" ---
    text_35 = visual.TextStim(win=win, name='text_35',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    key_resp_8 = keyboard.Keyboard(deviceName='key_resp_8')
    polygon2_3 = visual.ShapeStim(
        win=win, name='polygon2_3',
        size=(0.05, 0.05), vertices='circle',
        ori=0.0, pos=(-0.8,-0.7), draggable=False, anchor='bottom-left',
        lineWidth=1.0,
        colorSpace='rgb', lineColor=None, fillColor='white',
        opacity=None, depth=-5.0, interpolate=True)
    
    # --- Initialize components for Routine "black" ---
    text_20 = visual.TextStim(win=win, name='text_20',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color=[-1.0000, -1.0000, -1.0000], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "break_now" ---
    text_7 = visual.TextStim(win=win, name='text_7',
        text='Break\n10 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    text_8 = visual.TextStim(win=win, name='text_8',
        text='Break\n9 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    text_9 = visual.TextStim(win=win, name='text_9',
        text='Break\n8 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    text_10 = visual.TextStim(win=win, name='text_10',
        text='Break\n7 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    text_11 = visual.TextStim(win=win, name='text_11',
        text='Break\n6 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-4.0);
    text_12 = visual.TextStim(win=win, name='text_12',
        text='Break \n5 seconds left\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-5.0);
    text_13 = visual.TextStim(win=win, name='text_13',
        text='Break\n4 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-7.0);
    text_14 = visual.TextStim(win=win, name='text_14',
        text='Break\n3 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-8.0);
    text_15 = visual.TextStim(win=win, name='text_15',
        text='Break\n2 seconds left\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-9.0);
    text_16 = visual.TextStim(win=win, name='text_16',
        text='Break\n1 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-10.0);
    
    # --- Initialize components for Routine "Rest" ---
    text_18 = visual.TextStim(win=win, name='text_18',
        text='Take a longer pause to rest your eyes and flex your fingers.\n\nWhen you are ready for the next block of trials, press the 1 to start. ',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from code_5
    timerStarted = False
    key_resp_4 = keyboard.Keyboard(deviceName='key_resp_4')
    
    # --- Initialize components for Routine "Instruc_Main" ---
    text_21 = visual.TextStim(win=win, name='text_21',
        text='You will see a 4-character study string, such as  "A B C D" followed by a test item, such as "C". \n\nIf the letter was the SAME as one in the study string, then press the 1.\n\n                                              Same =1\n  \nIf it was DIFFERENT, press 2. You will not receive feedback on these trials.\n\n                                             Different=2\n\nWhen you are sure you understand this, press the 1 to start. ',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from code_7
    timerStarted = False
    key_resp_6 = keyboard.Keyboard(deviceName='key_resp_6')
    
    # --- Initialize components for Routine "fixation" ---
    fixa = visual.TextStim(win=win, name='fixa',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "stud_4" ---
    text_30 = visual.TextStim(win=win, name='text_30',
        text='',
        font='Arial',
        pos=(-0.3, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    text_31 = visual.TextStim(win=win, name='text_31',
        text='',
        font='Arial',
        pos=(-0.1, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    text_32 = visual.TextStim(win=win, name='text_32',
        text='',
        font='Arial',
        pos=(0.1, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    text_33 = visual.TextStim(win=win, name='text_33',
        text='',
        font='Arial',
        pos=(0.3, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-4.0);
    polygon1_4 = visual.ShapeStim(
        win=win, name='polygon1_4',
        size=(0.05, 0.05), vertices='circle',
        ori=0.0, pos=(-0.8, -0.7), draggable=False, anchor='bottom-left',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='black', fillColor=[-1.0000, -1.0000, -1.0000],
        opacity=1.0, depth=-6.0, interpolate=True)
    
    # --- Initialize components for Routine "fixation" ---
    fixa = visual.TextStim(win=win, name='fixa',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "tes_4" ---
    text_36 = visual.TextStim(win=win, name='text_36',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.2, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    key_resp_9 = keyboard.Keyboard(deviceName='key_resp_9')
    polygon2_4 = visual.ShapeStim(
        win=win, name='polygon2_4',
        size=(0.05, 0.05), vertices='circle',
        ori=0.0, pos=(-0.8,-0.7), draggable=False, anchor='bottom-left',
        lineWidth=1.0,
        colorSpace='rgb', lineColor=None, fillColor='white',
        opacity=None, depth=-5.0, interpolate=True)
    
    # --- Initialize components for Routine "black" ---
    text_20 = visual.TextStim(win=win, name='text_20',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color=[-1.0000, -1.0000, -1.0000], colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "break_now" ---
    text_7 = visual.TextStim(win=win, name='text_7',
        text='Break\n10 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    text_8 = visual.TextStim(win=win, name='text_8',
        text='Break\n9 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    text_9 = visual.TextStim(win=win, name='text_9',
        text='Break\n8 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-2.0);
    text_10 = visual.TextStim(win=win, name='text_10',
        text='Break\n7 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    text_11 = visual.TextStim(win=win, name='text_11',
        text='Break\n6 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-4.0);
    text_12 = visual.TextStim(win=win, name='text_12',
        text='Break \n5 seconds left\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-5.0);
    text_13 = visual.TextStim(win=win, name='text_13',
        text='Break\n4 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-7.0);
    text_14 = visual.TextStim(win=win, name='text_14',
        text='Break\n3 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-8.0);
    text_15 = visual.TextStim(win=win, name='text_15',
        text='Break\n2 seconds left\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-9.0);
    text_16 = visual.TextStim(win=win, name='text_16',
        text='Break\n1 seconds left',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-10.0);
    
    # --- Initialize components for Routine "end_screen" ---
    text_19 = visual.TextStim(win=win, name='text_19',
        text='Thank You For Participating!\n\n[press 1 to exit program]',
        font='Open Sans',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp_5 = keyboard.Keyboard(deviceName='key_resp_5')
    
    # --- Initialize components for Routine "end_trial" ---
    end2 = visual.TextStim(win=win, name='end2',
        text='Thanks for participating. Please let the experimenter know you have finished.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "wait_for_t" ---
    # create an object to store info about Routine wait_for_t
    wait_for_t = data.Routine(
        name='wait_for_t',
        components=[wait, start],
    )
    wait_for_t.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for start
    start.keys = []
    start.rt = []
    _start_allKeys = []
    # store start times for wait_for_t
    wait_for_t.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    wait_for_t.tStart = globalClock.getTime(format='float')
    wait_for_t.status = STARTED
    thisExp.addData('wait_for_t.started', wait_for_t.tStart)
    wait_for_t.maxDuration = None
    # keep track of which components have finished
    wait_for_tComponents = wait_for_t.components
    for thisComponent in wait_for_t.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "wait_for_t" ---
    wait_for_t.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *wait* updates
        
        # if wait is starting this frame...
        if wait.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            wait.frameNStart = frameN  # exact frame index
            wait.tStart = t  # local t and not account for scr refresh
            wait.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(wait, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'wait.started')
            # update status
            wait.status = STARTED
            wait.setAutoDraw(True)
        
        # if wait is active this frame...
        if wait.status == STARTED:
            # update params
            pass
        
        # *start* updates
        waitOnFlip = False
        
        # if start is starting this frame...
        if start.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            start.frameNStart = frameN  # exact frame index
            start.tStart = t  # local t and not account for scr refresh
            start.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(start, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'start.started')
            # update status
            start.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(start.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(start.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if start.status == STARTED and not waitOnFlip:
            theseKeys = start.getKeys(keyList=['1'], ignoreKeys=["escape"], waitRelease=False)
            _start_allKeys.extend(theseKeys)
            if len(_start_allKeys):
                start.keys = _start_allKeys[-1].name  # just the last key pressed
                start.rt = _start_allKeys[-1].rt
                start.duration = _start_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            wait_for_t.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in wait_for_t.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "wait_for_t" ---
    for thisComponent in wait_for_t.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for wait_for_t
    wait_for_t.tStop = globalClock.getTime(format='float')
    wait_for_t.tStopRefresh = tThisFlipGlobal
    thisExp.addData('wait_for_t.stopped', wait_for_t.tStop)
    # check responses
    if start.keys in ['', [], None]:  # No response was made
        start.keys = None
    thisExp.addData('start.keys',start.keys)
    if start.keys != None:  # we had a response
        thisExp.addData('start.rt', start.rt)
        thisExp.addData('start.duration', start.duration)
    thisExp.nextEntry()
    # the Routine "wait_for_t" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "instruct_practice" ---
    # create an object to store info about Routine instruct_practice
    instruct_practice = data.Routine(
        name='instruct_practice',
        components=[text, key_resp],
    )
    instruct_practice.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_1
    timerStarted = True
    beginTime=globalClock.getTime()
    instructStart=globalClock.getTime()-beginTime
    thisExp.addData("instructStart",0)
    # create starting attributes for key_resp
    key_resp.keys = []
    key_resp.rt = []
    _key_resp_allKeys = []
    # store start times for instruct_practice
    instruct_practice.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instruct_practice.tStart = globalClock.getTime(format='float')
    instruct_practice.status = STARTED
    thisExp.addData('instruct_practice.started', instruct_practice.tStart)
    instruct_practice.maxDuration = None
    # keep track of which components have finished
    instruct_practiceComponents = instruct_practice.components
    for thisComponent in instruct_practice.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instruct_practice" ---
    instruct_practice.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text* updates
        
        # if text is starting this frame...
        if text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text.frameNStart = frameN  # exact frame index
            text.tStart = t  # local t and not account for scr refresh
            text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text.started')
            # update status
            text.status = STARTED
            text.setAutoDraw(True)
        
        # if text is active this frame...
        if text.status == STARTED:
            # update params
            pass
        
        # *key_resp* updates
        waitOnFlip = False
        
        # if key_resp is starting this frame...
        if key_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp.frameNStart = frameN  # exact frame index
            key_resp.tStart = t  # local t and not account for scr refresh
            key_resp.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp.started')
            # update status
            key_resp.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp.status == STARTED and not waitOnFlip:
            theseKeys = key_resp.getKeys(keyList=['1'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_allKeys.extend(theseKeys)
            if len(_key_resp_allKeys):
                key_resp.keys = _key_resp_allKeys[-1].name  # just the last key pressed
                key_resp.rt = _key_resp_allKeys[-1].rt
                key_resp.duration = _key_resp_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            instruct_practice.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in instruct_practice.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instruct_practice" ---
    for thisComponent in instruct_practice.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instruct_practice
    instruct_practice.tStop = globalClock.getTime(format='float')
    instruct_practice.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instruct_practice.stopped', instruct_practice.tStop)
    # Run 'End Routine' code from code_1
    instructEnd=globalClock.getTime()
    thisExp.addData("instructEnd", instructEnd)
    instructDur=instructEnd-instructStart
    thisExp.addData("instructDur", instructDur)
    # check responses
    if key_resp.keys in ['', [], None]:  # No response was made
        key_resp.keys = None
    thisExp.addData('key_resp.keys',key_resp.keys)
    if key_resp.keys != None:  # we had a response
        thisExp.addData('key_resp.rt', key_resp.rt)
        thisExp.addData('key_resp.duration', key_resp.duration)
    thisExp.nextEntry()
    # the Routine "instruct_practice" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    ptrial = data.TrialHandler2(
        name='ptrial',
        nReps=1.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions(
        'PTrial.xlsx', 
        selection='0:1'
    )
    , 
        seed=None, 
    )
    thisExp.addLoop(ptrial)  # add the loop to the experiment
    thisPtrial = ptrial.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisPtrial.rgb)
    if thisPtrial != None:
        for paramName in thisPtrial:
            globals()[paramName] = thisPtrial[paramName]
    
    for thisPtrial in ptrial:
        currentLoop = ptrial
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        # abbreviate parameter names if possible (e.g. rgb = thisPtrial.rgb)
        if thisPtrial != None:
            for paramName in thisPtrial:
                globals()[paramName] = thisPtrial[paramName]
        
        # --- Prepare to start Routine "fixation" ---
        # create an object to store info about Routine fixation
        fixation = data.Routine(
            name='fixation',
            components=[fixa],
        )
        fixation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        fixa.setText('+')
        # store start times for fixation
        fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fixation.tStart = globalClock.getTime(format='float')
        fixation.status = STARTED
        thisExp.addData('fixation.started', fixation.tStart)
        # keep track of which components have finished
        fixationComponents = fixation.components
        for thisComponent in fixation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fixation" ---
        # if trial has changed, end Routine now
        if isinstance(ptrial, data.TrialHandler2) and thisPtrial.thisN != ptrial.thisTrial.thisN:
            continueRoutine = False
        fixation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixa* updates
            
            # if fixa is starting this frame...
            if fixa.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixa.frameNStart = frameN  # exact frame index
                fixa.tStart = t  # local t and not account for scr refresh
                fixa.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixa, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixa.started')
                # update status
                fixa.status = STARTED
                fixa.setAutoDraw(True)
            
            # if fixa is active this frame...
            if fixa.status == STARTED:
                # update params
                pass
            
            # if fixa is stopping this frame...
            if fixa.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixa.tStartRefresh + Beat-frameTolerance:
                    # keep track of stop time/frame for later
                    fixa.tStop = t  # not accounting for scr refresh
                    fixa.tStopRefresh = tThisFlipGlobal  # on global time
                    fixa.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixa.stopped')
                    # update status
                    fixa.status = FINISHED
                    fixa.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fixation.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fixation" ---
        for thisComponent in fixation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fixation
        fixation.tStop = globalClock.getTime(format='float')
        fixation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fixation.stopped', fixation.tStop)
        # the Routine "fixation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "prac_stud" ---
        # create an object to store info about Routine prac_stud
        prac_stud = data.Routine(
            name='prac_stud',
            components=[text_37, text_38, text_39, text_40, polygon1_5],
        )
        prac_stud.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        text_37.setText(StudyString1)
        text_38.setText(StudyString2)
        text_39.setText(StudyString3)
        text_40.setText(StudyString4)
        # Run 'Begin Routine' code from code_17
        trialStart=globalClock.getTime()
        thisExp.addData("trialStart",trialStart)
        # store start times for prac_stud
        prac_stud.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        prac_stud.tStart = globalClock.getTime(format='float')
        prac_stud.status = STARTED
        thisExp.addData('prac_stud.started', prac_stud.tStart)
        prac_stud.maxDuration = None
        # keep track of which components have finished
        prac_studComponents = prac_stud.components
        for thisComponent in prac_stud.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "prac_stud" ---
        # if trial has changed, end Routine now
        if isinstance(ptrial, data.TrialHandler2) and thisPtrial.thisN != ptrial.thisTrial.thisN:
            continueRoutine = False
        prac_stud.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 2.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_37* updates
            
            # if text_37 is starting this frame...
            if text_37.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_37.frameNStart = frameN  # exact frame index
                text_37.tStart = t  # local t and not account for scr refresh
                text_37.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_37, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_37.started')
                # update status
                text_37.status = STARTED
                text_37.setAutoDraw(True)
            
            # if text_37 is active this frame...
            if text_37.status == STARTED:
                # update params
                pass
            
            # if text_37 is stopping this frame...
            if text_37.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_37.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_37.tStop = t  # not accounting for scr refresh
                    text_37.tStopRefresh = tThisFlipGlobal  # on global time
                    text_37.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_37.stopped')
                    # update status
                    text_37.status = FINISHED
                    text_37.setAutoDraw(False)
            
            # *text_38* updates
            
            # if text_38 is starting this frame...
            if text_38.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_38.frameNStart = frameN  # exact frame index
                text_38.tStart = t  # local t and not account for scr refresh
                text_38.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_38, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_38.started')
                # update status
                text_38.status = STARTED
                text_38.setAutoDraw(True)
            
            # if text_38 is active this frame...
            if text_38.status == STARTED:
                # update params
                pass
            
            # if text_38 is stopping this frame...
            if text_38.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_38.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    text_38.tStop = t  # not accounting for scr refresh
                    text_38.tStopRefresh = tThisFlipGlobal  # on global time
                    text_38.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_38.stopped')
                    # update status
                    text_38.status = FINISHED
                    text_38.setAutoDraw(False)
            
            # *text_39* updates
            
            # if text_39 is starting this frame...
            if text_39.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_39.frameNStart = frameN  # exact frame index
                text_39.tStart = t  # local t and not account for scr refresh
                text_39.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_39, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_39.started')
                # update status
                text_39.status = STARTED
                text_39.setAutoDraw(True)
            
            # if text_39 is active this frame...
            if text_39.status == STARTED:
                # update params
                pass
            
            # if text_39 is stopping this frame...
            if text_39.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_39.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_39.tStop = t  # not accounting for scr refresh
                    text_39.tStopRefresh = tThisFlipGlobal  # on global time
                    text_39.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_39.stopped')
                    # update status
                    text_39.status = FINISHED
                    text_39.setAutoDraw(False)
            
            # *text_40* updates
            
            # if text_40 is starting this frame...
            if text_40.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_40.frameNStart = frameN  # exact frame index
                text_40.tStart = t  # local t and not account for scr refresh
                text_40.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_40, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_40.started')
                # update status
                text_40.status = STARTED
                text_40.setAutoDraw(True)
            
            # if text_40 is active this frame...
            if text_40.status == STARTED:
                # update params
                pass
            
            # if text_40 is stopping this frame...
            if text_40.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_40.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_40.tStop = t  # not accounting for scr refresh
                    text_40.tStopRefresh = tThisFlipGlobal  # on global time
                    text_40.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_40.stopped')
                    # update status
                    text_40.status = FINISHED
                    text_40.setAutoDraw(False)
            
            # *polygon1_5* updates
            
            # if polygon1_5 is starting this frame...
            if polygon1_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon1_5.frameNStart = frameN  # exact frame index
                polygon1_5.tStart = t  # local t and not account for scr refresh
                polygon1_5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon1_5, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'polygon1_5.started')
                # update status
                polygon1_5.status = STARTED
                polygon1_5.setAutoDraw(True)
            
            # if polygon1_5 is active this frame...
            if polygon1_5.status == STARTED:
                # update params
                pass
            
            # if polygon1_5 is stopping this frame...
            if polygon1_5.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > polygon1_5.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    polygon1_5.tStop = t  # not accounting for scr refresh
                    polygon1_5.tStopRefresh = tThisFlipGlobal  # on global time
                    polygon1_5.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'polygon1_5.stopped')
                    # update status
                    polygon1_5.status = FINISHED
                    polygon1_5.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                prac_stud.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in prac_stud.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "prac_stud" ---
        for thisComponent in prac_stud.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for prac_stud
        prac_stud.tStop = globalClock.getTime(format='float')
        prac_stud.tStopRefresh = tThisFlipGlobal
        thisExp.addData('prac_stud.stopped', prac_stud.tStop)
        # Run 'End Routine' code from code_17
        trialEnd=globalClock.getTime()
        thisExp.addData("trialEnd", trialEnd)
        trialDur=trialEnd-trialStart
        thisExp.addData("trialDur", trialDur)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if prac_stud.maxDurationReached:
            routineTimer.addTime(-prac_stud.maxDuration)
        elif prac_stud.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-2.000000)
        
        # --- Prepare to start Routine "fixation" ---
        # create an object to store info about Routine fixation
        fixation = data.Routine(
            name='fixation',
            components=[fixa],
        )
        fixation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        fixa.setText('+')
        # store start times for fixation
        fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fixation.tStart = globalClock.getTime(format='float')
        fixation.status = STARTED
        thisExp.addData('fixation.started', fixation.tStart)
        # keep track of which components have finished
        fixationComponents = fixation.components
        for thisComponent in fixation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fixation" ---
        # if trial has changed, end Routine now
        if isinstance(ptrial, data.TrialHandler2) and thisPtrial.thisN != ptrial.thisTrial.thisN:
            continueRoutine = False
        fixation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixa* updates
            
            # if fixa is starting this frame...
            if fixa.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixa.frameNStart = frameN  # exact frame index
                fixa.tStart = t  # local t and not account for scr refresh
                fixa.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixa, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixa.started')
                # update status
                fixa.status = STARTED
                fixa.setAutoDraw(True)
            
            # if fixa is active this frame...
            if fixa.status == STARTED:
                # update params
                pass
            
            # if fixa is stopping this frame...
            if fixa.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixa.tStartRefresh + Beat-frameTolerance:
                    # keep track of stop time/frame for later
                    fixa.tStop = t  # not accounting for scr refresh
                    fixa.tStopRefresh = tThisFlipGlobal  # on global time
                    fixa.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixa.stopped')
                    # update status
                    fixa.status = FINISHED
                    fixa.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fixation.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fixation" ---
        for thisComponent in fixation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fixation
        fixation.tStop = globalClock.getTime(format='float')
        fixation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fixation.stopped', fixation.tStop)
        # the Routine "fixation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "prac_tes" ---
        # create an object to store info about Routine prac_tes
        prac_tes = data.Routine(
            name='prac_tes',
            components=[text_41, key_resp_10, polygon2_5],
        )
        prac_tes.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code_18
        if CorrectAnswer == 2:    # target — letter present
            fillColor = "gray"
        else:                     # lure — letter absent
            fillColor = "red"
        # Run 'Begin Routine' code from code_19
        trialStart=globalClock.getTime()
        thisExp.addData("trialStart_test",trialStart)
        text_41.setText(TestItem)
        # create starting attributes for key_resp_10
        key_resp_10.keys = []
        key_resp_10.rt = []
        _key_resp_10_allKeys = []
        # store start times for prac_tes
        prac_tes.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        prac_tes.tStart = globalClock.getTime(format='float')
        prac_tes.status = STARTED
        thisExp.addData('prac_tes.started', prac_tes.tStart)
        prac_tes.maxDuration = None
        # keep track of which components have finished
        prac_tesComponents = prac_tes.components
        for thisComponent in prac_tes.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "prac_tes" ---
        # if trial has changed, end Routine now
        if isinstance(ptrial, data.TrialHandler2) and thisPtrial.thisN != ptrial.thisTrial.thisN:
            continueRoutine = False
        prac_tes.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 3.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_41* updates
            
            # if text_41 is starting this frame...
            if text_41.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_41.frameNStart = frameN  # exact frame index
                text_41.tStart = t  # local t and not account for scr refresh
                text_41.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_41, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_41.started')
                # update status
                text_41.status = STARTED
                text_41.setAutoDraw(True)
            
            # if text_41 is active this frame...
            if text_41.status == STARTED:
                # update params
                pass
            
            # if text_41 is stopping this frame...
            if text_41.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_41.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_41.tStop = t  # not accounting for scr refresh
                    text_41.tStopRefresh = tThisFlipGlobal  # on global time
                    text_41.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_41.stopped')
                    # update status
                    text_41.status = FINISHED
                    text_41.setAutoDraw(False)
            
            # *key_resp_10* updates
            waitOnFlip = False
            
            # if key_resp_10 is starting this frame...
            if key_resp_10.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_10.frameNStart = frameN  # exact frame index
                key_resp_10.tStart = t  # local t and not account for scr refresh
                key_resp_10.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_10, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_10.started')
                # update status
                key_resp_10.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_10.clock.reset)  # t=0 on next screen flip
            
            # if key_resp_10 is stopping this frame...
            if key_resp_10.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > key_resp_10.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    key_resp_10.tStop = t  # not accounting for scr refresh
                    key_resp_10.tStopRefresh = tThisFlipGlobal  # on global time
                    key_resp_10.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_10.stopped')
                    # update status
                    key_resp_10.status = FINISHED
                    key_resp_10.status = FINISHED
            if key_resp_10.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_10.getKeys(keyList=['1','2'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_10_allKeys.extend(theseKeys)
                if len(_key_resp_10_allKeys):
                    key_resp_10.keys = _key_resp_10_allKeys[-1].name  # just the last key pressed
                    key_resp_10.rt = _key_resp_10_allKeys[-1].rt
                    key_resp_10.duration = _key_resp_10_allKeys[-1].duration
                    # was this correct?
                    correct_key = '1' if CorrectAnswer == 2 else '2'
                    if key_resp_10.keys == correct_key:
                        key_resp_10.corr = 1
                    else:
                        key_resp_10.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # *polygon2_5* updates
            
            # if polygon2_5 is starting this frame...
            if polygon2_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon2_5.frameNStart = frameN  # exact frame index
                polygon2_5.tStart = t  # local t and not account for scr refresh
                polygon2_5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon2_5, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'polygon2_5.started')
                # update status
                polygon2_5.status = STARTED
                polygon2_5.setAutoDraw(True)
            
            # if polygon2_5 is active this frame...
            if polygon2_5.status == STARTED:
                # update params
                polygon2_5.setFillColor(fillColor, log=False)
                polygon2_5.setLineColor('', log=False)
            
            # if polygon2_5 is stopping this frame...
            if polygon2_5.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > polygon2_5.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    polygon2_5.tStop = t  # not accounting for scr refresh
                    polygon2_5.tStopRefresh = tThisFlipGlobal  # on global time
                    polygon2_5.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'polygon2_5.stopped')
                    # update status
                    polygon2_5.status = FINISHED
                    polygon2_5.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                prac_tes.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in prac_tes.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "prac_tes" ---
        for thisComponent in prac_tes.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for prac_tes
        prac_tes.tStop = globalClock.getTime(format='float')
        prac_tes.tStopRefresh = tThisFlipGlobal
        thisExp.addData('prac_tes.stopped', prac_tes.tStop)
        # Run 'End Routine' code from code_19
        trialEnd=globalClock.getTime()
        thisExp.addData("trialEnd_test", trialEnd)
        trialDur=trialEnd-trialStart
        thisExp.addData("trialDur_test", trialDur)
        # check responses
        if key_resp_10.keys in ['', [], None]:  # No response was made
            key_resp_10.keys = None
            # was no response the correct answer?!
            if str(CorrectAnswer).lower() == 'none':
               key_resp_10.corr = 1;  # correct non-response
            else:
               key_resp_10.corr = 0;  # failed to respond (incorrectly)
        # store data for ptrial (TrialHandler)
        ptrial.addData('key_resp_10.keys',key_resp_10.keys)
        ptrial.addData('key_resp_10.corr', key_resp_10.corr)
        if key_resp_10.keys != None:  # we had a response
            ptrial.addData('key_resp_10.rt', key_resp_10.rt)
            ptrial.addData('key_resp_10.duration', key_resp_10.duration)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if prac_tes.maxDurationReached:
            routineTimer.addTime(-prac_tes.maxDuration)
        elif prac_tes.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-3.000000)
        
        # --- Prepare to start Routine "FEEDBACK" ---
        # create an object to store info about Routine FEEDBACK
        FEEDBACK = data.Routine(
            name='FEEDBACK',
            components=[fb],
        )
        FEEDBACK.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from fb_code
        # Check if the key press was correct or not.
        # This routine will need to follow another routine with a 
        # key response component in it called "key_resp" 
        # and the "store correct" option enabled. 
        # If your experiment is missing that you will 
        # not receive feedback and an error message will be displayed.
        
        # If a key response component has been added and feedback is functioning.
        # 1. remove lines 12, 13, 15, 22 and 23.
        # 2. dedent lines 16 to 21
        
        fb_text = 'no key_resp component found - look at the Std out window for info'
        fb_col = 'black'
        
        try:
            if key_resp_10.corr:
                fb_text = 'Correct!'
                fb_col = 'blue'
            else:
                fb_text = 'Incorrect'
                fb_col = 'blue'
        except:
            print('Make sure that you have:\n1. a routine with a keyboard component in it called "key_resp"\n 2. In the key_Resp component in the "data" tab select "Store Correct".\n in the "Correct answer" field use "$corrAns" (where corrAns is a column header in your conditions file indicating the correct key press')
        
        fb.setColor(fb_col, colorSpace='rgb')
        fb.setText(fb_text)
        # store start times for FEEDBACK
        FEEDBACK.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        FEEDBACK.tStart = globalClock.getTime(format='float')
        FEEDBACK.status = STARTED
        thisExp.addData('FEEDBACK.started', FEEDBACK.tStart)
        FEEDBACK.maxDuration = None
        # keep track of which components have finished
        FEEDBACKComponents = FEEDBACK.components
        for thisComponent in FEEDBACK.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "FEEDBACK" ---
        # if trial has changed, end Routine now
        if isinstance(ptrial, data.TrialHandler2) and thisPtrial.thisN != ptrial.thisTrial.thisN:
            continueRoutine = False
        FEEDBACK.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fb* updates
            
            # if fb is starting this frame...
            if fb.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fb.frameNStart = frameN  # exact frame index
                fb.tStart = t  # local t and not account for scr refresh
                fb.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fb, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fb.started')
                # update status
                fb.status = STARTED
                fb.setAutoDraw(True)
            
            # if fb is active this frame...
            if fb.status == STARTED:
                # update params
                pass
            
            # if fb is stopping this frame...
            if fb.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fb.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    fb.tStop = t  # not accounting for scr refresh
                    fb.tStopRefresh = tThisFlipGlobal  # on global time
                    fb.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fb.stopped')
                    # update status
                    fb.status = FINISHED
                    fb.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                FEEDBACK.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in FEEDBACK.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "FEEDBACK" ---
        for thisComponent in FEEDBACK.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for FEEDBACK
        FEEDBACK.tStop = globalClock.getTime(format='float')
        FEEDBACK.tStopRefresh = tThisFlipGlobal
        thisExp.addData('FEEDBACK.stopped', FEEDBACK.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if FEEDBACK.maxDurationReached:
            routineTimer.addTime(-FEEDBACK.maxDuration)
        elif FEEDBACK.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
    # completed 1.0 repeats of 'ptrial'
    
    
    # --- Prepare to start Routine "Instruc_Main" ---
    # create an object to store info about Routine Instruc_Main
    Instruc_Main = data.Routine(
        name='Instruc_Main',
        components=[text_21, key_resp_6],
    )
    Instruc_Main.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_7
    timerStarted = True
    beginTime=globalClock.getTime()
    instructStart=globalClock.getTime()-beginTime
    thisExp.addData("instructStart",0)
    # create starting attributes for key_resp_6
    key_resp_6.keys = []
    key_resp_6.rt = []
    _key_resp_6_allKeys = []
    # store start times for Instruc_Main
    Instruc_Main.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instruc_Main.tStart = globalClock.getTime(format='float')
    Instruc_Main.status = STARTED
    thisExp.addData('Instruc_Main.started', Instruc_Main.tStart)
    Instruc_Main.maxDuration = None
    # keep track of which components have finished
    Instruc_MainComponents = Instruc_Main.components
    for thisComponent in Instruc_Main.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instruc_Main" ---
    Instruc_Main.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_21* updates
        
        # if text_21 is starting this frame...
        if text_21.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_21.frameNStart = frameN  # exact frame index
            text_21.tStart = t  # local t and not account for scr refresh
            text_21.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_21, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_21.started')
            # update status
            text_21.status = STARTED
            text_21.setAutoDraw(True)
        
        # if text_21 is active this frame...
        if text_21.status == STARTED:
            # update params
            pass
        
        # *key_resp_6* updates
        waitOnFlip = False
        
        # if key_resp_6 is starting this frame...
        if key_resp_6.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_6.frameNStart = frameN  # exact frame index
            key_resp_6.tStart = t  # local t and not account for scr refresh
            key_resp_6.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_6, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp_6.started')
            # update status
            key_resp_6.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_6.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_6.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_6.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_6.getKeys(keyList=['1'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_6_allKeys.extend(theseKeys)
            if len(_key_resp_6_allKeys):
                key_resp_6.keys = _key_resp_6_allKeys[-1].name  # just the last key pressed
                key_resp_6.rt = _key_resp_6_allKeys[-1].rt
                key_resp_6.duration = _key_resp_6_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Instruc_Main.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Instruc_Main.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instruc_Main" ---
    for thisComponent in Instruc_Main.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instruc_Main
    Instruc_Main.tStop = globalClock.getTime(format='float')
    Instruc_Main.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instruc_Main.stopped', Instruc_Main.tStop)
    # Run 'End Routine' code from code_7
    instructEnd=globalClock.getTime()
    thisExp.addData("instructEnd", instructEnd)
    instructDur=instructEnd-instructStart
    thisExp.addData("instructDur", instructDur)
    # check responses
    if key_resp_6.keys in ['', [], None]:  # No response was made
        key_resp_6.keys = None
    thisExp.addData('key_resp_6.keys',key_resp_6.keys)
    if key_resp_6.keys != None:  # we had a response
        thisExp.addData('key_resp_6.rt', key_resp_6.rt)
        thisExp.addData('key_resp_6.duration', key_resp_6.duration)
    thisExp.nextEntry()
    # the Routine "Instruc_Main" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trial_loop_1 = data.TrialHandler2(
        name='trial_loop_1',
        nReps=144.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
    )
    thisExp.addLoop(trial_loop_1)  # add the loop to the experiment
    thisTrial_loop_1 = trial_loop_1.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_loop_1.rgb)
    if thisTrial_loop_1 != None:
        for paramName in thisTrial_loop_1:
            globals()[paramName] = thisTrial_loop_1[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial_loop_1 in trial_loop_1:
        currentLoop = trial_loop_1
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_loop_1.rgb)
        if thisTrial_loop_1 != None:
            for paramName in thisTrial_loop_1:
                globals()[paramName] = thisTrial_loop_1[paramName]
        
        # --- Prepare to start Routine "fixation" ---
        # create an object to store info about Routine fixation
        fixation = data.Routine(
            name='fixation',
            components=[fixa],
        )
        fixation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        fixa.setText('+')
        # store start times for fixation
        fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fixation.tStart = globalClock.getTime(format='float')
        fixation.status = STARTED
        thisExp.addData('fixation.started', fixation.tStart)
        # keep track of which components have finished
        fixationComponents = fixation.components
        for thisComponent in fixation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fixation" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_1, data.TrialHandler2) and thisTrial_loop_1.thisN != trial_loop_1.thisTrial.thisN:
            continueRoutine = False
        fixation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixa* updates
            
            # if fixa is starting this frame...
            if fixa.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixa.frameNStart = frameN  # exact frame index
                fixa.tStart = t  # local t and not account for scr refresh
                fixa.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixa, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixa.started')
                # update status
                fixa.status = STARTED
                fixa.setAutoDraw(True)
            
            # if fixa is active this frame...
            if fixa.status == STARTED:
                # update params
                pass
            
            # if fixa is stopping this frame...
            if fixa.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixa.tStartRefresh + Beat-frameTolerance:
                    # keep track of stop time/frame for later
                    fixa.tStop = t  # not accounting for scr refresh
                    fixa.tStopRefresh = tThisFlipGlobal  # on global time
                    fixa.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixa.stopped')
                    # update status
                    fixa.status = FINISHED
                    fixa.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fixation.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fixation" ---
        for thisComponent in fixation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fixation
        fixation.tStop = globalClock.getTime(format='float')
        fixation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fixation.stopped', fixation.tStop)
        # the Routine "fixation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "stud" ---
        # create an object to store info about Routine stud
        stud = data.Routine(
            name='stud',
            components=[text_2, text_3, text_5, text_6, polygon_study_trial_1],
        )
        stud.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from Choose_Sequence
        this_trial = trials_list1[trial_loop_1.thisN]
        study_list = ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]
        studyString1 = study_list[this_trial[0]]
        studyString2 = study_list[this_trial[1]]
        studyString3 = study_list[this_trial[2]]
        studyString4 = study_list[this_trial[3]]
        
        text_2.setText(studyString1)
        text_3.setText(studyString2)
        text_5.setText(studyString3)
        text_6.setText(studyString4)
        # Run 'Begin Routine' code from code_2
        trialStart=globalClock.getTime()
        thisExp.addData("trialStart",trialStart)
        # store start times for stud
        stud.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        stud.tStart = globalClock.getTime(format='float')
        stud.status = STARTED
        thisExp.addData('stud.started', stud.tStart)
        stud.maxDuration = None
        # keep track of which components have finished
        studComponents = stud.components
        for thisComponent in stud.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "stud" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_1, data.TrialHandler2) and thisTrial_loop_1.thisN != trial_loop_1.thisTrial.thisN:
            continueRoutine = False
        stud.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 2.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_2* updates
            
            # if text_2 is starting this frame...
            if text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_2.frameNStart = frameN  # exact frame index
                text_2.tStart = t  # local t and not account for scr refresh
                text_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_2.started')
                # update status
                text_2.status = STARTED
                text_2.setAutoDraw(True)
            
            # if text_2 is active this frame...
            if text_2.status == STARTED:
                # update params
                pass
            
            # if text_2 is stopping this frame...
            if text_2.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_2.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_2.tStop = t  # not accounting for scr refresh
                    text_2.tStopRefresh = tThisFlipGlobal  # on global time
                    text_2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_2.stopped')
                    # update status
                    text_2.status = FINISHED
                    text_2.setAutoDraw(False)
            
            # *text_3* updates
            
            # if text_3 is starting this frame...
            if text_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_3.frameNStart = frameN  # exact frame index
                text_3.tStart = t  # local t and not account for scr refresh
                text_3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_3.started')
                # update status
                text_3.status = STARTED
                text_3.setAutoDraw(True)
            
            # if text_3 is active this frame...
            if text_3.status == STARTED:
                # update params
                pass
            
            # if text_3 is stopping this frame...
            if text_3.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_3.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    text_3.tStop = t  # not accounting for scr refresh
                    text_3.tStopRefresh = tThisFlipGlobal  # on global time
                    text_3.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_3.stopped')
                    # update status
                    text_3.status = FINISHED
                    text_3.setAutoDraw(False)
            
            # *text_5* updates
            
            # if text_5 is starting this frame...
            if text_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_5.frameNStart = frameN  # exact frame index
                text_5.tStart = t  # local t and not account for scr refresh
                text_5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_5, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_5.started')
                # update status
                text_5.status = STARTED
                text_5.setAutoDraw(True)
            
            # if text_5 is active this frame...
            if text_5.status == STARTED:
                # update params
                pass
            
            # if text_5 is stopping this frame...
            if text_5.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_5.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_5.tStop = t  # not accounting for scr refresh
                    text_5.tStopRefresh = tThisFlipGlobal  # on global time
                    text_5.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_5.stopped')
                    # update status
                    text_5.status = FINISHED
                    text_5.setAutoDraw(False)
            
            # *text_6* updates
            
            # if text_6 is starting this frame...
            if text_6.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_6.frameNStart = frameN  # exact frame index
                text_6.tStart = t  # local t and not account for scr refresh
                text_6.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_6, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_6.started')
                # update status
                text_6.status = STARTED
                text_6.setAutoDraw(True)
            
            # if text_6 is active this frame...
            if text_6.status == STARTED:
                # update params
                pass
            
            # if text_6 is stopping this frame...
            if text_6.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_6.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_6.tStop = t  # not accounting for scr refresh
                    text_6.tStopRefresh = tThisFlipGlobal  # on global time
                    text_6.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_6.stopped')
                    # update status
                    text_6.status = FINISHED
                    text_6.setAutoDraw(False)
            
            # *polygon_study_trial_1* updates
            
            # if polygon_study_trial_1 is starting this frame...
            if polygon_study_trial_1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon_study_trial_1.frameNStart = frameN  # exact frame index
                polygon_study_trial_1.tStart = t  # local t and not account for scr refresh
                polygon_study_trial_1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon_study_trial_1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'polygon_study_trial_1.started')
                # update status
                polygon_study_trial_1.status = STARTED
                polygon_study_trial_1.setAutoDraw(True)
            
            # if polygon_study_trial_1 is active this frame...
            if polygon_study_trial_1.status == STARTED:
                # update params
                pass
            
            # if polygon_study_trial_1 is stopping this frame...
            if polygon_study_trial_1.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > polygon_study_trial_1.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    polygon_study_trial_1.tStop = t  # not accounting for scr refresh
                    polygon_study_trial_1.tStopRefresh = tThisFlipGlobal  # on global time
                    polygon_study_trial_1.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'polygon_study_trial_1.stopped')
                    # update status
                    polygon_study_trial_1.status = FINISHED
                    polygon_study_trial_1.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                stud.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in stud.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "stud" ---
        for thisComponent in stud.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for stud
        stud.tStop = globalClock.getTime(format='float')
        stud.tStopRefresh = tThisFlipGlobal
        thisExp.addData('stud.stopped', stud.tStop)
        # Run 'End Routine' code from Choose_Sequence
        thisExp.addData('studyString1', studyString1)
        thisExp.addData('studyString2', studyString2)
        thisExp.addData('studyString3', studyString3)
        thisExp.addData('studyString4', studyString4)
        
        # optional but often useful
        thisExp.addData('studyString', 
                        studyString1 + studyString2 + studyString3 + studyString4)
        # Run 'End Routine' code from code_2
        trialEnd=globalClock.getTime()
        thisExp.addData("trialEnd", trialEnd)
        trialDur=trialEnd-trialStart
        thisExp.addData("trialDur", trialDur)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if stud.maxDurationReached:
            routineTimer.addTime(-stud.maxDuration)
        elif stud.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-2.000000)
        
        # --- Prepare to start Routine "fixation" ---
        # create an object to store info about Routine fixation
        fixation = data.Routine(
            name='fixation',
            components=[fixa],
        )
        fixation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        fixa.setText('+')
        # store start times for fixation
        fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fixation.tStart = globalClock.getTime(format='float')
        fixation.status = STARTED
        thisExp.addData('fixation.started', fixation.tStart)
        # keep track of which components have finished
        fixationComponents = fixation.components
        for thisComponent in fixation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fixation" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_1, data.TrialHandler2) and thisTrial_loop_1.thisN != trial_loop_1.thisTrial.thisN:
            continueRoutine = False
        fixation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixa* updates
            
            # if fixa is starting this frame...
            if fixa.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixa.frameNStart = frameN  # exact frame index
                fixa.tStart = t  # local t and not account for scr refresh
                fixa.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixa, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixa.started')
                # update status
                fixa.status = STARTED
                fixa.setAutoDraw(True)
            
            # if fixa is active this frame...
            if fixa.status == STARTED:
                # update params
                pass
            
            # if fixa is stopping this frame...
            if fixa.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixa.tStartRefresh + Beat-frameTolerance:
                    # keep track of stop time/frame for later
                    fixa.tStop = t  # not accounting for scr refresh
                    fixa.tStopRefresh = tThisFlipGlobal  # on global time
                    fixa.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixa.stopped')
                    # update status
                    fixa.status = FINISHED
                    fixa.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fixation.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fixation" ---
        for thisComponent in fixation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fixation
        fixation.tStop = globalClock.getTime(format='float')
        fixation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fixation.stopped', fixation.tStop)
        # the Routine "fixation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "tes" ---
        # create an object to store info about Routine tes
        tes = data.Routine(
            name='tes',
            components=[text_4, key_resp_2, polygon2],
        )
        tes.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code_6
        if CorrectAnswer == 2:    # target — letter present
            fillColor = "gray"
        else:                     # lure — letter absent
            fillColor = "red"
        # Run 'Begin Routine' code from Choose_Test
        letter_list = ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]
        testItem = letter_list[test_list1[trial_loop_1.thisN]]
        # Run 'Begin Routine' code from code_3
        trialStart=globalClock.getTime()
        thisExp.addData("trialStart_test",trialStart)
        text_4.setText(testItem)
        # create starting attributes for key_resp_2
        key_resp_2.keys = []
        key_resp_2.rt = []
        _key_resp_2_allKeys = []
        polygon2.setFillColor(fillColor)
        # store start times for tes
        tes.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        tes.tStart = globalClock.getTime(format='float')
        tes.status = STARTED
        thisExp.addData('tes.started', tes.tStart)
        tes.maxDuration = None
        # keep track of which components have finished
        tesComponents = tes.components
        for thisComponent in tes.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "tes" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_1, data.TrialHandler2) and thisTrial_loop_1.thisN != trial_loop_1.thisTrial.thisN:
            continueRoutine = False
        tes.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 3.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_4* updates
            
            # if text_4 is starting this frame...
            if text_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_4.frameNStart = frameN  # exact frame index
                text_4.tStart = t  # local t and not account for scr refresh
                text_4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_4.started')
                # update status
                text_4.status = STARTED
                text_4.setAutoDraw(True)
            
            # if text_4 is active this frame...
            if text_4.status == STARTED:
                # update params
                pass
            
            # if text_4 is stopping this frame...
            if text_4.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_4.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_4.tStop = t  # not accounting for scr refresh
                    text_4.tStopRefresh = tThisFlipGlobal  # on global time
                    text_4.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_4.stopped')
                    # update status
                    text_4.status = FINISHED
                    text_4.setAutoDraw(False)
            
            # *key_resp_2* updates
            waitOnFlip = False
            
            # if key_resp_2 is starting this frame...
            if key_resp_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_2.frameNStart = frameN  # exact frame index
                key_resp_2.tStart = t  # local t and not account for scr refresh
                key_resp_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_2.started')
                # update status
                key_resp_2.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_2.clock.reset)  # t=0 on next screen flip
            
            # if key_resp_2 is stopping this frame...
            if key_resp_2.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > key_resp_2.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    key_resp_2.tStop = t  # not accounting for scr refresh
                    key_resp_2.tStopRefresh = tThisFlipGlobal  # on global time
                    key_resp_2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_2.stopped')
                    # update status
                    key_resp_2.status = FINISHED
                    key_resp_2.status = FINISHED
            if key_resp_2.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_2.getKeys(keyList=['1','2'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_2_allKeys.extend(theseKeys)
                if len(_key_resp_2_allKeys):
                    key_resp_2.keys = _key_resp_2_allKeys[-1].name  # just the last key pressed
                    key_resp_2.rt = _key_resp_2_allKeys[-1].rt
                    key_resp_2.duration = _key_resp_2_allKeys[-1].duration
                    # was this correct?
                    correct_key = '1' if CorrectAnswer == 2 else '2'
                    if key_resp_2.keys == correct_key:
                        key_resp_2.corr = 1
                    else:
                        key_resp_2.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # *polygon2* updates
            
            # if polygon2 is starting this frame...
            if polygon2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon2.frameNStart = frameN  # exact frame index
                polygon2.tStart = t  # local t and not account for scr refresh
                polygon2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'polygon2.started')
                # update status
                polygon2.status = STARTED
                polygon2.setAutoDraw(True)
            
            # if polygon2 is active this frame...
            if polygon2.status == STARTED:
                # update params
                polygon2.setLineColor('', log=False)
            
            # if polygon2 is stopping this frame...
            if polygon2.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > polygon2.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    polygon2.tStop = t  # not accounting for scr refresh
                    polygon2.tStopRefresh = tThisFlipGlobal  # on global time
                    polygon2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'polygon2.stopped')
                    # update status
                    polygon2.status = FINISHED
                    polygon2.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                tes.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in tes.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "tes" ---
        for thisComponent in tes.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for tes
        tes.tStop = globalClock.getTime(format='float')
        tes.tStopRefresh = tThisFlipGlobal
        thisExp.addData('tes.stopped', tes.tStop)
        # Run 'End Routine' code from Choose_Test
        thisExp.addData('testItem', testItem)
        # Run 'End Routine' code from code_3
        trialEnd=globalClock.getTime()
        thisExp.addData("trialEnd_test", trialEnd)
        trialDur=trialEnd-trialStart
        thisExp.addData("trialDur_test", trialDur)
        # check responses
        if key_resp_2.keys in ['', [], None]:  # No response was made
            key_resp_2.keys = None
            # was no response the correct answer?!
            if str(CorrectAnswer).lower() == 'none':
               key_resp_2.corr = 1;  # correct non-response
            else:
               key_resp_2.corr = 0;  # failed to respond (incorrectly)
        # store data for trial_loop_1 (TrialHandler)
        trial_loop_1.addData('key_resp_2.keys',key_resp_2.keys)
        trial_loop_1.addData('key_resp_2.corr', key_resp_2.corr)
        if key_resp_2.keys != None:  # we had a response
            trial_loop_1.addData('key_resp_2.rt', key_resp_2.rt)
            trial_loop_1.addData('key_resp_2.duration', key_resp_2.duration)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if tes.maxDurationReached:
            routineTimer.addTime(-tes.maxDuration)
        elif tes.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-3.000000)
        
        # --- Prepare to start Routine "black" ---
        # create an object to store info about Routine black
        black = data.Routine(
            name='black',
            components=[text_20],
        )
        black.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for black
        black.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        black.tStart = globalClock.getTime(format='float')
        black.status = STARTED
        thisExp.addData('black.started', black.tStart)
        black.maxDuration = None
        # keep track of which components have finished
        blackComponents = black.components
        for thisComponent in black.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "black" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_1, data.TrialHandler2) and thisTrial_loop_1.thisN != trial_loop_1.thisTrial.thisN:
            continueRoutine = False
        black.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.8:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_20* updates
            
            # if text_20 is starting this frame...
            if text_20.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_20.frameNStart = frameN  # exact frame index
                text_20.tStart = t  # local t and not account for scr refresh
                text_20.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_20, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_20.started')
                # update status
                text_20.status = STARTED
                text_20.setAutoDraw(True)
            
            # if text_20 is active this frame...
            if text_20.status == STARTED:
                # update params
                pass
            
            # if text_20 is stopping this frame...
            if text_20.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_20.tStartRefresh + .8-frameTolerance:
                    # keep track of stop time/frame for later
                    text_20.tStop = t  # not accounting for scr refresh
                    text_20.tStopRefresh = tThisFlipGlobal  # on global time
                    text_20.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_20.stopped')
                    # update status
                    text_20.status = FINISHED
                    text_20.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                black.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in black.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "black" ---
        for thisComponent in black.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for black
        black.tStop = globalClock.getTime(format='float')
        black.tStopRefresh = tThisFlipGlobal
        thisExp.addData('black.stopped', black.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if black.maxDurationReached:
            routineTimer.addTime(-black.maxDuration)
        elif black.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.800000)
        thisExp.nextEntry()
        
    # completed 144.0 repeats of 'trial_loop_1'
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    # get names of stimulus parameters
    if trial_loop_1.trialList in ([], [None], None):
        params = []
    else:
        params = trial_loop_1.trialList[0].keys()
    # save data for this loop
    trial_loop_1.saveAsExcel(filename + '.xlsx', sheetName='trial_loop_1',
        stimOut=params,
        dataOut=['n','all_mean','all_std', 'all_raw'])
    trial_loop_1.saveAsText(filename + 'trial_loop_1.csv', delim=',',
        stimOut=params,
        dataOut=['n','all_mean','all_std', 'all_raw'])
    
    # --- Prepare to start Routine "break_now" ---
    # create an object to store info about Routine break_now
    break_now = data.Routine(
        name='break_now',
        components=[text_7, text_8, text_9, text_10, text_11, text_12, text_13, text_14, text_15, text_16],
    )
    break_now.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for break_now
    break_now.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    break_now.tStart = globalClock.getTime(format='float')
    break_now.status = STARTED
    thisExp.addData('break_now.started', break_now.tStart)
    break_now.maxDuration = None
    # keep track of which components have finished
    break_nowComponents = break_now.components
    for thisComponent in break_now.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "break_now" ---
    break_now.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 10.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_7* updates
        
        # if text_7 is starting this frame...
        if text_7.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_7.frameNStart = frameN  # exact frame index
            text_7.tStart = t  # local t and not account for scr refresh
            text_7.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_7, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_7.started')
            # update status
            text_7.status = STARTED
            text_7.setAutoDraw(True)
        
        # if text_7 is active this frame...
        if text_7.status == STARTED:
            # update params
            pass
        
        # if text_7 is stopping this frame...
        if text_7.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_7.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_7.tStop = t  # not accounting for scr refresh
                text_7.tStopRefresh = tThisFlipGlobal  # on global time
                text_7.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_7.stopped')
                # update status
                text_7.status = FINISHED
                text_7.setAutoDraw(False)
        
        # *text_8* updates
        
        # if text_8 is starting this frame...
        if text_8.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
            # keep track of start time/frame for later
            text_8.frameNStart = frameN  # exact frame index
            text_8.tStart = t  # local t and not account for scr refresh
            text_8.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_8, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_8.started')
            # update status
            text_8.status = STARTED
            text_8.setAutoDraw(True)
        
        # if text_8 is active this frame...
        if text_8.status == STARTED:
            # update params
            pass
        
        # if text_8 is stopping this frame...
        if text_8.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_8.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_8.tStop = t  # not accounting for scr refresh
                text_8.tStopRefresh = tThisFlipGlobal  # on global time
                text_8.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_8.stopped')
                # update status
                text_8.status = FINISHED
                text_8.setAutoDraw(False)
        
        # *text_9* updates
        
        # if text_9 is starting this frame...
        if text_9.status == NOT_STARTED and tThisFlip >= 2-frameTolerance:
            # keep track of start time/frame for later
            text_9.frameNStart = frameN  # exact frame index
            text_9.tStart = t  # local t and not account for scr refresh
            text_9.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_9, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_9.started')
            # update status
            text_9.status = STARTED
            text_9.setAutoDraw(True)
        
        # if text_9 is active this frame...
        if text_9.status == STARTED:
            # update params
            pass
        
        # if text_9 is stopping this frame...
        if text_9.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_9.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_9.tStop = t  # not accounting for scr refresh
                text_9.tStopRefresh = tThisFlipGlobal  # on global time
                text_9.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_9.stopped')
                # update status
                text_9.status = FINISHED
                text_9.setAutoDraw(False)
        
        # *text_10* updates
        
        # if text_10 is starting this frame...
        if text_10.status == NOT_STARTED and tThisFlip >= 3-frameTolerance:
            # keep track of start time/frame for later
            text_10.frameNStart = frameN  # exact frame index
            text_10.tStart = t  # local t and not account for scr refresh
            text_10.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_10, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_10.started')
            # update status
            text_10.status = STARTED
            text_10.setAutoDraw(True)
        
        # if text_10 is active this frame...
        if text_10.status == STARTED:
            # update params
            pass
        
        # if text_10 is stopping this frame...
        if text_10.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_10.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_10.tStop = t  # not accounting for scr refresh
                text_10.tStopRefresh = tThisFlipGlobal  # on global time
                text_10.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_10.stopped')
                # update status
                text_10.status = FINISHED
                text_10.setAutoDraw(False)
        
        # *text_11* updates
        
        # if text_11 is starting this frame...
        if text_11.status == NOT_STARTED and tThisFlip >= 4-frameTolerance:
            # keep track of start time/frame for later
            text_11.frameNStart = frameN  # exact frame index
            text_11.tStart = t  # local t and not account for scr refresh
            text_11.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_11, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_11.started')
            # update status
            text_11.status = STARTED
            text_11.setAutoDraw(True)
        
        # if text_11 is active this frame...
        if text_11.status == STARTED:
            # update params
            pass
        
        # if text_11 is stopping this frame...
        if text_11.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_11.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_11.tStop = t  # not accounting for scr refresh
                text_11.tStopRefresh = tThisFlipGlobal  # on global time
                text_11.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_11.stopped')
                # update status
                text_11.status = FINISHED
                text_11.setAutoDraw(False)
        
        # *text_12* updates
        
        # if text_12 is starting this frame...
        if text_12.status == NOT_STARTED and tThisFlip >= 5-frameTolerance:
            # keep track of start time/frame for later
            text_12.frameNStart = frameN  # exact frame index
            text_12.tStart = t  # local t and not account for scr refresh
            text_12.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_12, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_12.started')
            # update status
            text_12.status = STARTED
            text_12.setAutoDraw(True)
        
        # if text_12 is active this frame...
        if text_12.status == STARTED:
            # update params
            pass
        
        # if text_12 is stopping this frame...
        if text_12.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_12.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_12.tStop = t  # not accounting for scr refresh
                text_12.tStopRefresh = tThisFlipGlobal  # on global time
                text_12.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_12.stopped')
                # update status
                text_12.status = FINISHED
                text_12.setAutoDraw(False)
        # Run 'Each Frame' code from code
        if trial_loop_1.thisTrialN not in [29,59,89,119,149,179,209,239,269]:
            continueRoutine=False
        
        # *text_13* updates
        
        # if text_13 is starting this frame...
        if text_13.status == NOT_STARTED and tThisFlip >= 6-frameTolerance:
            # keep track of start time/frame for later
            text_13.frameNStart = frameN  # exact frame index
            text_13.tStart = t  # local t and not account for scr refresh
            text_13.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_13, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_13.started')
            # update status
            text_13.status = STARTED
            text_13.setAutoDraw(True)
        
        # if text_13 is active this frame...
        if text_13.status == STARTED:
            # update params
            pass
        
        # if text_13 is stopping this frame...
        if text_13.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_13.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_13.tStop = t  # not accounting for scr refresh
                text_13.tStopRefresh = tThisFlipGlobal  # on global time
                text_13.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_13.stopped')
                # update status
                text_13.status = FINISHED
                text_13.setAutoDraw(False)
        
        # *text_14* updates
        
        # if text_14 is starting this frame...
        if text_14.status == NOT_STARTED and tThisFlip >= 7-frameTolerance:
            # keep track of start time/frame for later
            text_14.frameNStart = frameN  # exact frame index
            text_14.tStart = t  # local t and not account for scr refresh
            text_14.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_14, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_14.started')
            # update status
            text_14.status = STARTED
            text_14.setAutoDraw(True)
        
        # if text_14 is active this frame...
        if text_14.status == STARTED:
            # update params
            pass
        
        # if text_14 is stopping this frame...
        if text_14.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_14.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_14.tStop = t  # not accounting for scr refresh
                text_14.tStopRefresh = tThisFlipGlobal  # on global time
                text_14.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_14.stopped')
                # update status
                text_14.status = FINISHED
                text_14.setAutoDraw(False)
        
        # *text_15* updates
        
        # if text_15 is starting this frame...
        if text_15.status == NOT_STARTED and tThisFlip >= 8-frameTolerance:
            # keep track of start time/frame for later
            text_15.frameNStart = frameN  # exact frame index
            text_15.tStart = t  # local t and not account for scr refresh
            text_15.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_15, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_15.started')
            # update status
            text_15.status = STARTED
            text_15.setAutoDraw(True)
        
        # if text_15 is active this frame...
        if text_15.status == STARTED:
            # update params
            pass
        
        # if text_15 is stopping this frame...
        if text_15.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_15.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_15.tStop = t  # not accounting for scr refresh
                text_15.tStopRefresh = tThisFlipGlobal  # on global time
                text_15.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_15.stopped')
                # update status
                text_15.status = FINISHED
                text_15.setAutoDraw(False)
        
        # *text_16* updates
        
        # if text_16 is starting this frame...
        if text_16.status == NOT_STARTED and tThisFlip >= 9-frameTolerance:
            # keep track of start time/frame for later
            text_16.frameNStart = frameN  # exact frame index
            text_16.tStart = t  # local t and not account for scr refresh
            text_16.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_16, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_16.started')
            # update status
            text_16.status = STARTED
            text_16.setAutoDraw(True)
        
        # if text_16 is active this frame...
        if text_16.status == STARTED:
            # update params
            pass
        
        # if text_16 is stopping this frame...
        if text_16.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_16.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_16.tStop = t  # not accounting for scr refresh
                text_16.tStopRefresh = tThisFlipGlobal  # on global time
                text_16.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_16.stopped')
                # update status
                text_16.status = FINISHED
                text_16.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break_now.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in break_now.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "break_now" ---
    for thisComponent in break_now.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for break_now
    break_now.tStop = globalClock.getTime(format='float')
    break_now.tStopRefresh = tThisFlipGlobal
    thisExp.addData('break_now.stopped', break_now.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if break_now.maxDurationReached:
        routineTimer.addTime(-break_now.maxDuration)
    elif break_now.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-10.000000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "Rest" ---
    # create an object to store info about Routine Rest
    Rest = data.Routine(
        name='Rest',
        components=[text_18, key_resp_4],
    )
    Rest.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_5
    timerStarted = True
    beginTime=globalClock.getTime()
    instructStart=globalClock.getTime()-beginTime
    thisExp.addData("instructStart",0)
    # create starting attributes for key_resp_4
    key_resp_4.keys = []
    key_resp_4.rt = []
    _key_resp_4_allKeys = []
    # store start times for Rest
    Rest.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Rest.tStart = globalClock.getTime(format='float')
    Rest.status = STARTED
    thisExp.addData('Rest.started', Rest.tStart)
    Rest.maxDuration = None
    # keep track of which components have finished
    RestComponents = Rest.components
    for thisComponent in Rest.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Rest" ---
    Rest.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_18* updates
        
        # if text_18 is starting this frame...
        if text_18.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_18.frameNStart = frameN  # exact frame index
            text_18.tStart = t  # local t and not account for scr refresh
            text_18.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_18, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_18.started')
            # update status
            text_18.status = STARTED
            text_18.setAutoDraw(True)
        
        # if text_18 is active this frame...
        if text_18.status == STARTED:
            # update params
            pass
        
        # *key_resp_4* updates
        waitOnFlip = False
        
        # if key_resp_4 is starting this frame...
        if key_resp_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_4.frameNStart = frameN  # exact frame index
            key_resp_4.tStart = t  # local t and not account for scr refresh
            key_resp_4.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_4, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp_4.started')
            # update status
            key_resp_4.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_4.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_4.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_4.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_4.getKeys(keyList=['1'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_4_allKeys.extend(theseKeys)
            if len(_key_resp_4_allKeys):
                key_resp_4.keys = _key_resp_4_allKeys[-1].name  # just the last key pressed
                key_resp_4.rt = _key_resp_4_allKeys[-1].rt
                key_resp_4.duration = _key_resp_4_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Rest.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Rest.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Rest" ---
    for thisComponent in Rest.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Rest
    Rest.tStop = globalClock.getTime(format='float')
    Rest.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Rest.stopped', Rest.tStop)
    # Run 'End Routine' code from code_5
    instructEnd=globalClock.getTime()
    thisExp.addData("instructEnd", instructEnd)
    instructDur=instructEnd-instructStart
    thisExp.addData("instructDur", instructDur)
    # check responses
    if key_resp_4.keys in ['', [], None]:  # No response was made
        key_resp_4.keys = None
    thisExp.addData('key_resp_4.keys',key_resp_4.keys)
    if key_resp_4.keys != None:  # we had a response
        thisExp.addData('key_resp_4.rt', key_resp_4.rt)
        thisExp.addData('key_resp_4.duration', key_resp_4.duration)
    thisExp.nextEntry()
    # the Routine "Rest" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "Instruc_Main" ---
    # create an object to store info about Routine Instruc_Main
    Instruc_Main = data.Routine(
        name='Instruc_Main',
        components=[text_21, key_resp_6],
    )
    Instruc_Main.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_7
    timerStarted = True
    beginTime=globalClock.getTime()
    instructStart=globalClock.getTime()-beginTime
    thisExp.addData("instructStart",0)
    # create starting attributes for key_resp_6
    key_resp_6.keys = []
    key_resp_6.rt = []
    _key_resp_6_allKeys = []
    # store start times for Instruc_Main
    Instruc_Main.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instruc_Main.tStart = globalClock.getTime(format='float')
    Instruc_Main.status = STARTED
    thisExp.addData('Instruc_Main.started', Instruc_Main.tStart)
    Instruc_Main.maxDuration = None
    # keep track of which components have finished
    Instruc_MainComponents = Instruc_Main.components
    for thisComponent in Instruc_Main.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instruc_Main" ---
    Instruc_Main.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_21* updates
        
        # if text_21 is starting this frame...
        if text_21.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_21.frameNStart = frameN  # exact frame index
            text_21.tStart = t  # local t and not account for scr refresh
            text_21.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_21, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_21.started')
            # update status
            text_21.status = STARTED
            text_21.setAutoDraw(True)
        
        # if text_21 is active this frame...
        if text_21.status == STARTED:
            # update params
            pass
        
        # *key_resp_6* updates
        waitOnFlip = False
        
        # if key_resp_6 is starting this frame...
        if key_resp_6.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_6.frameNStart = frameN  # exact frame index
            key_resp_6.tStart = t  # local t and not account for scr refresh
            key_resp_6.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_6, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp_6.started')
            # update status
            key_resp_6.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_6.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_6.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_6.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_6.getKeys(keyList=['1'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_6_allKeys.extend(theseKeys)
            if len(_key_resp_6_allKeys):
                key_resp_6.keys = _key_resp_6_allKeys[-1].name  # just the last key pressed
                key_resp_6.rt = _key_resp_6_allKeys[-1].rt
                key_resp_6.duration = _key_resp_6_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Instruc_Main.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Instruc_Main.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instruc_Main" ---
    for thisComponent in Instruc_Main.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instruc_Main
    Instruc_Main.tStop = globalClock.getTime(format='float')
    Instruc_Main.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instruc_Main.stopped', Instruc_Main.tStop)
    # Run 'End Routine' code from code_7
    instructEnd=globalClock.getTime()
    thisExp.addData("instructEnd", instructEnd)
    instructDur=instructEnd-instructStart
    thisExp.addData("instructDur", instructDur)
    # check responses
    if key_resp_6.keys in ['', [], None]:  # No response was made
        key_resp_6.keys = None
    thisExp.addData('key_resp_6.keys',key_resp_6.keys)
    if key_resp_6.keys != None:  # we had a response
        thisExp.addData('key_resp_6.rt', key_resp_6.rt)
        thisExp.addData('key_resp_6.duration', key_resp_6.duration)
    thisExp.nextEntry()
    # the Routine "Instruc_Main" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trial_loop_2 = data.TrialHandler2(
        name='trial_loop_2',
        nReps=144.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
    )
    thisExp.addLoop(trial_loop_2)  # add the loop to the experiment
    thisTrial_loop_2 = trial_loop_2.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_loop_2.rgb)
    if thisTrial_loop_2 != None:
        for paramName in thisTrial_loop_2:
            globals()[paramName] = thisTrial_loop_2[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial_loop_2 in trial_loop_2:
        currentLoop = trial_loop_2
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_loop_2.rgb)
        if thisTrial_loop_2 != None:
            for paramName in thisTrial_loop_2:
                globals()[paramName] = thisTrial_loop_2[paramName]
        
        # --- Prepare to start Routine "fixation" ---
        # create an object to store info about Routine fixation
        fixation = data.Routine(
            name='fixation',
            components=[fixa],
        )
        fixation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        fixa.setText('+')
        # store start times for fixation
        fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fixation.tStart = globalClock.getTime(format='float')
        fixation.status = STARTED
        thisExp.addData('fixation.started', fixation.tStart)
        # keep track of which components have finished
        fixationComponents = fixation.components
        for thisComponent in fixation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fixation" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_2, data.TrialHandler2) and thisTrial_loop_2.thisN != trial_loop_2.thisTrial.thisN:
            continueRoutine = False
        fixation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixa* updates
            
            # if fixa is starting this frame...
            if fixa.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixa.frameNStart = frameN  # exact frame index
                fixa.tStart = t  # local t and not account for scr refresh
                fixa.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixa, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixa.started')
                # update status
                fixa.status = STARTED
                fixa.setAutoDraw(True)
            
            # if fixa is active this frame...
            if fixa.status == STARTED:
                # update params
                pass
            
            # if fixa is stopping this frame...
            if fixa.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixa.tStartRefresh + Beat-frameTolerance:
                    # keep track of stop time/frame for later
                    fixa.tStop = t  # not accounting for scr refresh
                    fixa.tStopRefresh = tThisFlipGlobal  # on global time
                    fixa.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixa.stopped')
                    # update status
                    fixa.status = FINISHED
                    fixa.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fixation.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fixation" ---
        for thisComponent in fixation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fixation
        fixation.tStop = globalClock.getTime(format='float')
        fixation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fixation.stopped', fixation.tStop)
        # the Routine "fixation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "stud_2" ---
        # create an object to store info about Routine stud_2
        stud_2 = data.Routine(
            name='stud_2',
            components=[studystr_1, studystr_2, studystr_3, studystr_4, polygon_study_trial_2],
        )
        stud_2.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from Choose_Sequence_2
        this_trial = trials_list2[trial_loop_2.thisN]
        study_list = ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]
        studyString1 = study_list[this_trial[0]]
        studyString2 = study_list[this_trial[1]]
        studyString3 = study_list[this_trial[2]]
        studyString4 = study_list[this_trial[3]]
        
        studystr_1.setText(studyString1)
        studystr_2.setText(studyString2)
        studystr_3.setText(studyString3)
        studystr_4.setText(studyString4)
        # Run 'Begin Routine' code from code_8
        trialStart=globalClock.getTime()
        thisExp.addData("trialStart",trialStart)
        # store start times for stud_2
        stud_2.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        stud_2.tStart = globalClock.getTime(format='float')
        stud_2.status = STARTED
        thisExp.addData('stud_2.started', stud_2.tStart)
        stud_2.maxDuration = None
        # keep track of which components have finished
        stud_2Components = stud_2.components
        for thisComponent in stud_2.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "stud_2" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_2, data.TrialHandler2) and thisTrial_loop_2.thisN != trial_loop_2.thisTrial.thisN:
            continueRoutine = False
        stud_2.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 2.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *studystr_1* updates
            
            # if studystr_1 is starting this frame...
            if studystr_1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                studystr_1.frameNStart = frameN  # exact frame index
                studystr_1.tStart = t  # local t and not account for scr refresh
                studystr_1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(studystr_1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'studystr_1.started')
                # update status
                studystr_1.status = STARTED
                studystr_1.setAutoDraw(True)
            
            # if studystr_1 is active this frame...
            if studystr_1.status == STARTED:
                # update params
                pass
            
            # if studystr_1 is stopping this frame...
            if studystr_1.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > studystr_1.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    studystr_1.tStop = t  # not accounting for scr refresh
                    studystr_1.tStopRefresh = tThisFlipGlobal  # on global time
                    studystr_1.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'studystr_1.stopped')
                    # update status
                    studystr_1.status = FINISHED
                    studystr_1.setAutoDraw(False)
            
            # *studystr_2* updates
            
            # if studystr_2 is starting this frame...
            if studystr_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                studystr_2.frameNStart = frameN  # exact frame index
                studystr_2.tStart = t  # local t and not account for scr refresh
                studystr_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(studystr_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'studystr_2.started')
                # update status
                studystr_2.status = STARTED
                studystr_2.setAutoDraw(True)
            
            # if studystr_2 is active this frame...
            if studystr_2.status == STARTED:
                # update params
                pass
            
            # if studystr_2 is stopping this frame...
            if studystr_2.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > studystr_2.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    studystr_2.tStop = t  # not accounting for scr refresh
                    studystr_2.tStopRefresh = tThisFlipGlobal  # on global time
                    studystr_2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'studystr_2.stopped')
                    # update status
                    studystr_2.status = FINISHED
                    studystr_2.setAutoDraw(False)
            
            # *studystr_3* updates
            
            # if studystr_3 is starting this frame...
            if studystr_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                studystr_3.frameNStart = frameN  # exact frame index
                studystr_3.tStart = t  # local t and not account for scr refresh
                studystr_3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(studystr_3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'studystr_3.started')
                # update status
                studystr_3.status = STARTED
                studystr_3.setAutoDraw(True)
            
            # if studystr_3 is active this frame...
            if studystr_3.status == STARTED:
                # update params
                pass
            
            # if studystr_3 is stopping this frame...
            if studystr_3.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > studystr_3.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    studystr_3.tStop = t  # not accounting for scr refresh
                    studystr_3.tStopRefresh = tThisFlipGlobal  # on global time
                    studystr_3.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'studystr_3.stopped')
                    # update status
                    studystr_3.status = FINISHED
                    studystr_3.setAutoDraw(False)
            
            # *studystr_4* updates
            
            # if studystr_4 is starting this frame...
            if studystr_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                studystr_4.frameNStart = frameN  # exact frame index
                studystr_4.tStart = t  # local t and not account for scr refresh
                studystr_4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(studystr_4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'studystr_4.started')
                # update status
                studystr_4.status = STARTED
                studystr_4.setAutoDraw(True)
            
            # if studystr_4 is active this frame...
            if studystr_4.status == STARTED:
                # update params
                pass
            
            # if studystr_4 is stopping this frame...
            if studystr_4.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > studystr_4.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    studystr_4.tStop = t  # not accounting for scr refresh
                    studystr_4.tStopRefresh = tThisFlipGlobal  # on global time
                    studystr_4.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'studystr_4.stopped')
                    # update status
                    studystr_4.status = FINISHED
                    studystr_4.setAutoDraw(False)
            
            # *polygon_study_trial_2* updates
            
            # if polygon_study_trial_2 is starting this frame...
            if polygon_study_trial_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon_study_trial_2.frameNStart = frameN  # exact frame index
                polygon_study_trial_2.tStart = t  # local t and not account for scr refresh
                polygon_study_trial_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon_study_trial_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'polygon_study_trial_2.started')
                # update status
                polygon_study_trial_2.status = STARTED
                polygon_study_trial_2.setAutoDraw(True)
            
            # if polygon_study_trial_2 is active this frame...
            if polygon_study_trial_2.status == STARTED:
                # update params
                pass
            
            # if polygon_study_trial_2 is stopping this frame...
            if polygon_study_trial_2.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > polygon_study_trial_2.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    polygon_study_trial_2.tStop = t  # not accounting for scr refresh
                    polygon_study_trial_2.tStopRefresh = tThisFlipGlobal  # on global time
                    polygon_study_trial_2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'polygon_study_trial_2.stopped')
                    # update status
                    polygon_study_trial_2.status = FINISHED
                    polygon_study_trial_2.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                stud_2.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in stud_2.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "stud_2" ---
        for thisComponent in stud_2.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for stud_2
        stud_2.tStop = globalClock.getTime(format='float')
        stud_2.tStopRefresh = tThisFlipGlobal
        thisExp.addData('stud_2.stopped', stud_2.tStop)
        # Run 'End Routine' code from Choose_Sequence_2
        thisExp.addData('studyString1', studyString1)
        thisExp.addData('studyString2', studyString2)
        thisExp.addData('studyString3', studyString3)
        thisExp.addData('studyString4', studyString4)
        
        # optional but often useful
        thisExp.addData('studyString', 
                        studyString1 + studyString2 + studyString3 + studyString4)
        # Run 'End Routine' code from code_8
        trialEnd=globalClock.getTime()
        thisExp.addData("trialEnd", trialEnd)
        trialDur=trialEnd-trialStart
        thisExp.addData("trialDur", trialDur)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if stud_2.maxDurationReached:
            routineTimer.addTime(-stud_2.maxDuration)
        elif stud_2.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-2.000000)
        
        # --- Prepare to start Routine "fixation" ---
        # create an object to store info about Routine fixation
        fixation = data.Routine(
            name='fixation',
            components=[fixa],
        )
        fixation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        fixa.setText('+')
        # store start times for fixation
        fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fixation.tStart = globalClock.getTime(format='float')
        fixation.status = STARTED
        thisExp.addData('fixation.started', fixation.tStart)
        # keep track of which components have finished
        fixationComponents = fixation.components
        for thisComponent in fixation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fixation" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_2, data.TrialHandler2) and thisTrial_loop_2.thisN != trial_loop_2.thisTrial.thisN:
            continueRoutine = False
        fixation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixa* updates
            
            # if fixa is starting this frame...
            if fixa.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixa.frameNStart = frameN  # exact frame index
                fixa.tStart = t  # local t and not account for scr refresh
                fixa.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixa, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixa.started')
                # update status
                fixa.status = STARTED
                fixa.setAutoDraw(True)
            
            # if fixa is active this frame...
            if fixa.status == STARTED:
                # update params
                pass
            
            # if fixa is stopping this frame...
            if fixa.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixa.tStartRefresh + Beat-frameTolerance:
                    # keep track of stop time/frame for later
                    fixa.tStop = t  # not accounting for scr refresh
                    fixa.tStopRefresh = tThisFlipGlobal  # on global time
                    fixa.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixa.stopped')
                    # update status
                    fixa.status = FINISHED
                    fixa.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fixation.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fixation" ---
        for thisComponent in fixation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fixation
        fixation.tStop = globalClock.getTime(format='float')
        fixation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fixation.stopped', fixation.tStop)
        # the Routine "fixation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "tes_2" ---
        # create an object to store info about Routine tes_2
        tes_2 = data.Routine(
            name='tes_2',
            components=[text_34, key_resp_7, polygon_probe],
        )
        tes_2.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from Choose_Test_2
        letter_list = ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]
        testItem = letter_list[test_list2[trial_loop_2.thisN]]
        # Run 'Begin Routine' code from code_11
        if CorrectAnswer == 2:    # target — letter present
            fillColor = "gray"
        else:                     # lure — letter absent
            fillColor = "red"
        # Run 'Begin Routine' code from code_12
        trialStart=globalClock.getTime()
        thisExp.addData("trialStart_test",trialStart)
        text_34.setText(testItem)
        # create starting attributes for key_resp_7
        key_resp_7.keys = []
        key_resp_7.rt = []
        _key_resp_7_allKeys = []
        # store start times for tes_2
        tes_2.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        tes_2.tStart = globalClock.getTime(format='float')
        tes_2.status = STARTED
        thisExp.addData('tes_2.started', tes_2.tStart)
        tes_2.maxDuration = None
        # keep track of which components have finished
        tes_2Components = tes_2.components
        for thisComponent in tes_2.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "tes_2" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_2, data.TrialHandler2) and thisTrial_loop_2.thisN != trial_loop_2.thisTrial.thisN:
            continueRoutine = False
        tes_2.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 3.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_34* updates
            
            # if text_34 is starting this frame...
            if text_34.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_34.frameNStart = frameN  # exact frame index
                text_34.tStart = t  # local t and not account for scr refresh
                text_34.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_34, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_34.started')
                # update status
                text_34.status = STARTED
                text_34.setAutoDraw(True)
            
            # if text_34 is active this frame...
            if text_34.status == STARTED:
                # update params
                pass
            
            # if text_34 is stopping this frame...
            if text_34.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_34.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_34.tStop = t  # not accounting for scr refresh
                    text_34.tStopRefresh = tThisFlipGlobal  # on global time
                    text_34.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_34.stopped')
                    # update status
                    text_34.status = FINISHED
                    text_34.setAutoDraw(False)
            
            # *key_resp_7* updates
            waitOnFlip = False
            
            # if key_resp_7 is starting this frame...
            if key_resp_7.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_7.frameNStart = frameN  # exact frame index
                key_resp_7.tStart = t  # local t and not account for scr refresh
                key_resp_7.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_7, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_7.started')
                # update status
                key_resp_7.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_7.clock.reset)  # t=0 on next screen flip
            
            # if key_resp_7 is stopping this frame...
            if key_resp_7.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > key_resp_7.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    key_resp_7.tStop = t  # not accounting for scr refresh
                    key_resp_7.tStopRefresh = tThisFlipGlobal  # on global time
                    key_resp_7.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_7.stopped')
                    # update status
                    key_resp_7.status = FINISHED
                    key_resp_7.status = FINISHED
            if key_resp_7.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_7.getKeys(keyList=['1','2'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_7_allKeys.extend(theseKeys)
                if len(_key_resp_7_allKeys):
                    key_resp_7.keys = _key_resp_7_allKeys[-1].name  # just the last key pressed
                    key_resp_7.rt = _key_resp_7_allKeys[-1].rt
                    key_resp_7.duration = _key_resp_7_allKeys[-1].duration
                    # was this correct?
                    correct_key = '1' if CorrectAnswer == 2 else '2'
                    if key_resp_7.keys == correct_key:
                        key_resp_7.corr = 1
                    else:
                        key_resp_7.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # *polygon_probe* updates
            
            # if polygon_probe is starting this frame...
            if polygon_probe.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon_probe.frameNStart = frameN  # exact frame index
                polygon_probe.tStart = t  # local t and not account for scr refresh
                polygon_probe.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon_probe, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'polygon_probe.started')
                # update status
                polygon_probe.status = STARTED
                polygon_probe.setAutoDraw(True)
            
            # if polygon_probe is active this frame...
            if polygon_probe.status == STARTED:
                # update params
                polygon_probe.setFillColor(fillColor, log=False)
                polygon_probe.setLineColor('', log=False)
            
            # if polygon_probe is stopping this frame...
            if polygon_probe.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > polygon_probe.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    polygon_probe.tStop = t  # not accounting for scr refresh
                    polygon_probe.tStopRefresh = tThisFlipGlobal  # on global time
                    polygon_probe.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'polygon_probe.stopped')
                    # update status
                    polygon_probe.status = FINISHED
                    polygon_probe.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                tes_2.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in tes_2.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "tes_2" ---
        for thisComponent in tes_2.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for tes_2
        tes_2.tStop = globalClock.getTime(format='float')
        tes_2.tStopRefresh = tThisFlipGlobal
        thisExp.addData('tes_2.stopped', tes_2.tStop)
        # Run 'End Routine' code from Choose_Test_2
        thisExp.addData('testItem', testItem)
        # Run 'End Routine' code from code_12
        trialEnd=globalClock.getTime()
        thisExp.addData("trialEnd_test", trialEnd)
        trialDur=trialEnd-trialStart
        thisExp.addData("trialDur_test", trialDur)
        # check responses
        if key_resp_7.keys in ['', [], None]:  # No response was made
            key_resp_7.keys = None
            # was no response the correct answer?!
            if str(CorrectAnswer).lower() == 'none':
               key_resp_7.corr = 1;  # correct non-response
            else:
               key_resp_7.corr = 0;  # failed to respond (incorrectly)
        # store data for trial_loop_2 (TrialHandler)
        trial_loop_2.addData('key_resp_7.keys',key_resp_7.keys)
        trial_loop_2.addData('key_resp_7.corr', key_resp_7.corr)
        if key_resp_7.keys != None:  # we had a response
            trial_loop_2.addData('key_resp_7.rt', key_resp_7.rt)
            trial_loop_2.addData('key_resp_7.duration', key_resp_7.duration)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if tes_2.maxDurationReached:
            routineTimer.addTime(-tes_2.maxDuration)
        elif tes_2.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-3.000000)
        
        # --- Prepare to start Routine "black" ---
        # create an object to store info about Routine black
        black = data.Routine(
            name='black',
            components=[text_20],
        )
        black.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for black
        black.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        black.tStart = globalClock.getTime(format='float')
        black.status = STARTED
        thisExp.addData('black.started', black.tStart)
        black.maxDuration = None
        # keep track of which components have finished
        blackComponents = black.components
        for thisComponent in black.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "black" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_2, data.TrialHandler2) and thisTrial_loop_2.thisN != trial_loop_2.thisTrial.thisN:
            continueRoutine = False
        black.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.8:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_20* updates
            
            # if text_20 is starting this frame...
            if text_20.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_20.frameNStart = frameN  # exact frame index
                text_20.tStart = t  # local t and not account for scr refresh
                text_20.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_20, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_20.started')
                # update status
                text_20.status = STARTED
                text_20.setAutoDraw(True)
            
            # if text_20 is active this frame...
            if text_20.status == STARTED:
                # update params
                pass
            
            # if text_20 is stopping this frame...
            if text_20.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_20.tStartRefresh + .8-frameTolerance:
                    # keep track of stop time/frame for later
                    text_20.tStop = t  # not accounting for scr refresh
                    text_20.tStopRefresh = tThisFlipGlobal  # on global time
                    text_20.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_20.stopped')
                    # update status
                    text_20.status = FINISHED
                    text_20.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                black.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in black.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "black" ---
        for thisComponent in black.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for black
        black.tStop = globalClock.getTime(format='float')
        black.tStopRefresh = tThisFlipGlobal
        thisExp.addData('black.stopped', black.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if black.maxDurationReached:
            routineTimer.addTime(-black.maxDuration)
        elif black.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.800000)
        thisExp.nextEntry()
        
    # completed 144.0 repeats of 'trial_loop_2'
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    # get names of stimulus parameters
    if trial_loop_2.trialList in ([], [None], None):
        params = []
    else:
        params = trial_loop_2.trialList[0].keys()
    # save data for this loop
    trial_loop_2.saveAsExcel(filename + '.xlsx', sheetName='trial_loop_2',
        stimOut=params,
        dataOut=['n','all_mean','all_std', 'all_raw'])
    trial_loop_2.saveAsText(filename + 'trial_loop_2.csv', delim=',',
        stimOut=params,
        dataOut=['n','all_mean','all_std', 'all_raw'])
    
    # --- Prepare to start Routine "break_now" ---
    # create an object to store info about Routine break_now
    break_now = data.Routine(
        name='break_now',
        components=[text_7, text_8, text_9, text_10, text_11, text_12, text_13, text_14, text_15, text_16],
    )
    break_now.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for break_now
    break_now.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    break_now.tStart = globalClock.getTime(format='float')
    break_now.status = STARTED
    thisExp.addData('break_now.started', break_now.tStart)
    break_now.maxDuration = None
    # keep track of which components have finished
    break_nowComponents = break_now.components
    for thisComponent in break_now.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "break_now" ---
    break_now.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 10.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_7* updates
        
        # if text_7 is starting this frame...
        if text_7.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_7.frameNStart = frameN  # exact frame index
            text_7.tStart = t  # local t and not account for scr refresh
            text_7.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_7, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_7.started')
            # update status
            text_7.status = STARTED
            text_7.setAutoDraw(True)
        
        # if text_7 is active this frame...
        if text_7.status == STARTED:
            # update params
            pass
        
        # if text_7 is stopping this frame...
        if text_7.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_7.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_7.tStop = t  # not accounting for scr refresh
                text_7.tStopRefresh = tThisFlipGlobal  # on global time
                text_7.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_7.stopped')
                # update status
                text_7.status = FINISHED
                text_7.setAutoDraw(False)
        
        # *text_8* updates
        
        # if text_8 is starting this frame...
        if text_8.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
            # keep track of start time/frame for later
            text_8.frameNStart = frameN  # exact frame index
            text_8.tStart = t  # local t and not account for scr refresh
            text_8.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_8, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_8.started')
            # update status
            text_8.status = STARTED
            text_8.setAutoDraw(True)
        
        # if text_8 is active this frame...
        if text_8.status == STARTED:
            # update params
            pass
        
        # if text_8 is stopping this frame...
        if text_8.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_8.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_8.tStop = t  # not accounting for scr refresh
                text_8.tStopRefresh = tThisFlipGlobal  # on global time
                text_8.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_8.stopped')
                # update status
                text_8.status = FINISHED
                text_8.setAutoDraw(False)
        
        # *text_9* updates
        
        # if text_9 is starting this frame...
        if text_9.status == NOT_STARTED and tThisFlip >= 2-frameTolerance:
            # keep track of start time/frame for later
            text_9.frameNStart = frameN  # exact frame index
            text_9.tStart = t  # local t and not account for scr refresh
            text_9.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_9, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_9.started')
            # update status
            text_9.status = STARTED
            text_9.setAutoDraw(True)
        
        # if text_9 is active this frame...
        if text_9.status == STARTED:
            # update params
            pass
        
        # if text_9 is stopping this frame...
        if text_9.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_9.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_9.tStop = t  # not accounting for scr refresh
                text_9.tStopRefresh = tThisFlipGlobal  # on global time
                text_9.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_9.stopped')
                # update status
                text_9.status = FINISHED
                text_9.setAutoDraw(False)
        
        # *text_10* updates
        
        # if text_10 is starting this frame...
        if text_10.status == NOT_STARTED and tThisFlip >= 3-frameTolerance:
            # keep track of start time/frame for later
            text_10.frameNStart = frameN  # exact frame index
            text_10.tStart = t  # local t and not account for scr refresh
            text_10.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_10, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_10.started')
            # update status
            text_10.status = STARTED
            text_10.setAutoDraw(True)
        
        # if text_10 is active this frame...
        if text_10.status == STARTED:
            # update params
            pass
        
        # if text_10 is stopping this frame...
        if text_10.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_10.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_10.tStop = t  # not accounting for scr refresh
                text_10.tStopRefresh = tThisFlipGlobal  # on global time
                text_10.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_10.stopped')
                # update status
                text_10.status = FINISHED
                text_10.setAutoDraw(False)
        
        # *text_11* updates
        
        # if text_11 is starting this frame...
        if text_11.status == NOT_STARTED and tThisFlip >= 4-frameTolerance:
            # keep track of start time/frame for later
            text_11.frameNStart = frameN  # exact frame index
            text_11.tStart = t  # local t and not account for scr refresh
            text_11.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_11, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_11.started')
            # update status
            text_11.status = STARTED
            text_11.setAutoDraw(True)
        
        # if text_11 is active this frame...
        if text_11.status == STARTED:
            # update params
            pass
        
        # if text_11 is stopping this frame...
        if text_11.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_11.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_11.tStop = t  # not accounting for scr refresh
                text_11.tStopRefresh = tThisFlipGlobal  # on global time
                text_11.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_11.stopped')
                # update status
                text_11.status = FINISHED
                text_11.setAutoDraw(False)
        
        # *text_12* updates
        
        # if text_12 is starting this frame...
        if text_12.status == NOT_STARTED and tThisFlip >= 5-frameTolerance:
            # keep track of start time/frame for later
            text_12.frameNStart = frameN  # exact frame index
            text_12.tStart = t  # local t and not account for scr refresh
            text_12.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_12, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_12.started')
            # update status
            text_12.status = STARTED
            text_12.setAutoDraw(True)
        
        # if text_12 is active this frame...
        if text_12.status == STARTED:
            # update params
            pass
        
        # if text_12 is stopping this frame...
        if text_12.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_12.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_12.tStop = t  # not accounting for scr refresh
                text_12.tStopRefresh = tThisFlipGlobal  # on global time
                text_12.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_12.stopped')
                # update status
                text_12.status = FINISHED
                text_12.setAutoDraw(False)
        # Run 'Each Frame' code from code
        if trial_loop_1.thisTrialN not in [29,59,89,119,149,179,209,239,269]:
            continueRoutine=False
        
        # *text_13* updates
        
        # if text_13 is starting this frame...
        if text_13.status == NOT_STARTED and tThisFlip >= 6-frameTolerance:
            # keep track of start time/frame for later
            text_13.frameNStart = frameN  # exact frame index
            text_13.tStart = t  # local t and not account for scr refresh
            text_13.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_13, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_13.started')
            # update status
            text_13.status = STARTED
            text_13.setAutoDraw(True)
        
        # if text_13 is active this frame...
        if text_13.status == STARTED:
            # update params
            pass
        
        # if text_13 is stopping this frame...
        if text_13.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_13.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_13.tStop = t  # not accounting for scr refresh
                text_13.tStopRefresh = tThisFlipGlobal  # on global time
                text_13.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_13.stopped')
                # update status
                text_13.status = FINISHED
                text_13.setAutoDraw(False)
        
        # *text_14* updates
        
        # if text_14 is starting this frame...
        if text_14.status == NOT_STARTED and tThisFlip >= 7-frameTolerance:
            # keep track of start time/frame for later
            text_14.frameNStart = frameN  # exact frame index
            text_14.tStart = t  # local t and not account for scr refresh
            text_14.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_14, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_14.started')
            # update status
            text_14.status = STARTED
            text_14.setAutoDraw(True)
        
        # if text_14 is active this frame...
        if text_14.status == STARTED:
            # update params
            pass
        
        # if text_14 is stopping this frame...
        if text_14.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_14.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_14.tStop = t  # not accounting for scr refresh
                text_14.tStopRefresh = tThisFlipGlobal  # on global time
                text_14.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_14.stopped')
                # update status
                text_14.status = FINISHED
                text_14.setAutoDraw(False)
        
        # *text_15* updates
        
        # if text_15 is starting this frame...
        if text_15.status == NOT_STARTED and tThisFlip >= 8-frameTolerance:
            # keep track of start time/frame for later
            text_15.frameNStart = frameN  # exact frame index
            text_15.tStart = t  # local t and not account for scr refresh
            text_15.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_15, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_15.started')
            # update status
            text_15.status = STARTED
            text_15.setAutoDraw(True)
        
        # if text_15 is active this frame...
        if text_15.status == STARTED:
            # update params
            pass
        
        # if text_15 is stopping this frame...
        if text_15.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_15.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_15.tStop = t  # not accounting for scr refresh
                text_15.tStopRefresh = tThisFlipGlobal  # on global time
                text_15.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_15.stopped')
                # update status
                text_15.status = FINISHED
                text_15.setAutoDraw(False)
        
        # *text_16* updates
        
        # if text_16 is starting this frame...
        if text_16.status == NOT_STARTED and tThisFlip >= 9-frameTolerance:
            # keep track of start time/frame for later
            text_16.frameNStart = frameN  # exact frame index
            text_16.tStart = t  # local t and not account for scr refresh
            text_16.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_16, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_16.started')
            # update status
            text_16.status = STARTED
            text_16.setAutoDraw(True)
        
        # if text_16 is active this frame...
        if text_16.status == STARTED:
            # update params
            pass
        
        # if text_16 is stopping this frame...
        if text_16.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_16.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_16.tStop = t  # not accounting for scr refresh
                text_16.tStopRefresh = tThisFlipGlobal  # on global time
                text_16.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_16.stopped')
                # update status
                text_16.status = FINISHED
                text_16.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break_now.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in break_now.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "break_now" ---
    for thisComponent in break_now.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for break_now
    break_now.tStop = globalClock.getTime(format='float')
    break_now.tStopRefresh = tThisFlipGlobal
    thisExp.addData('break_now.stopped', break_now.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if break_now.maxDurationReached:
        routineTimer.addTime(-break_now.maxDuration)
    elif break_now.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-10.000000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "Rest" ---
    # create an object to store info about Routine Rest
    Rest = data.Routine(
        name='Rest',
        components=[text_18, key_resp_4],
    )
    Rest.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_5
    timerStarted = True
    beginTime=globalClock.getTime()
    instructStart=globalClock.getTime()-beginTime
    thisExp.addData("instructStart",0)
    # create starting attributes for key_resp_4
    key_resp_4.keys = []
    key_resp_4.rt = []
    _key_resp_4_allKeys = []
    # store start times for Rest
    Rest.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Rest.tStart = globalClock.getTime(format='float')
    Rest.status = STARTED
    thisExp.addData('Rest.started', Rest.tStart)
    Rest.maxDuration = None
    # keep track of which components have finished
    RestComponents = Rest.components
    for thisComponent in Rest.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Rest" ---
    Rest.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_18* updates
        
        # if text_18 is starting this frame...
        if text_18.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_18.frameNStart = frameN  # exact frame index
            text_18.tStart = t  # local t and not account for scr refresh
            text_18.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_18, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_18.started')
            # update status
            text_18.status = STARTED
            text_18.setAutoDraw(True)
        
        # if text_18 is active this frame...
        if text_18.status == STARTED:
            # update params
            pass
        
        # *key_resp_4* updates
        waitOnFlip = False
        
        # if key_resp_4 is starting this frame...
        if key_resp_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_4.frameNStart = frameN  # exact frame index
            key_resp_4.tStart = t  # local t and not account for scr refresh
            key_resp_4.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_4, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp_4.started')
            # update status
            key_resp_4.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_4.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_4.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_4.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_4.getKeys(keyList=['1'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_4_allKeys.extend(theseKeys)
            if len(_key_resp_4_allKeys):
                key_resp_4.keys = _key_resp_4_allKeys[-1].name  # just the last key pressed
                key_resp_4.rt = _key_resp_4_allKeys[-1].rt
                key_resp_4.duration = _key_resp_4_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Rest.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Rest.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Rest" ---
    for thisComponent in Rest.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Rest
    Rest.tStop = globalClock.getTime(format='float')
    Rest.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Rest.stopped', Rest.tStop)
    # Run 'End Routine' code from code_5
    instructEnd=globalClock.getTime()
    thisExp.addData("instructEnd", instructEnd)
    instructDur=instructEnd-instructStart
    thisExp.addData("instructDur", instructDur)
    # check responses
    if key_resp_4.keys in ['', [], None]:  # No response was made
        key_resp_4.keys = None
    thisExp.addData('key_resp_4.keys',key_resp_4.keys)
    if key_resp_4.keys != None:  # we had a response
        thisExp.addData('key_resp_4.rt', key_resp_4.rt)
        thisExp.addData('key_resp_4.duration', key_resp_4.duration)
    thisExp.nextEntry()
    # the Routine "Rest" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "Instruc_Main" ---
    # create an object to store info about Routine Instruc_Main
    Instruc_Main = data.Routine(
        name='Instruc_Main',
        components=[text_21, key_resp_6],
    )
    Instruc_Main.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_7
    timerStarted = True
    beginTime=globalClock.getTime()
    instructStart=globalClock.getTime()-beginTime
    thisExp.addData("instructStart",0)
    # create starting attributes for key_resp_6
    key_resp_6.keys = []
    key_resp_6.rt = []
    _key_resp_6_allKeys = []
    # store start times for Instruc_Main
    Instruc_Main.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instruc_Main.tStart = globalClock.getTime(format='float')
    Instruc_Main.status = STARTED
    thisExp.addData('Instruc_Main.started', Instruc_Main.tStart)
    Instruc_Main.maxDuration = None
    # keep track of which components have finished
    Instruc_MainComponents = Instruc_Main.components
    for thisComponent in Instruc_Main.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instruc_Main" ---
    Instruc_Main.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_21* updates
        
        # if text_21 is starting this frame...
        if text_21.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_21.frameNStart = frameN  # exact frame index
            text_21.tStart = t  # local t and not account for scr refresh
            text_21.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_21, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_21.started')
            # update status
            text_21.status = STARTED
            text_21.setAutoDraw(True)
        
        # if text_21 is active this frame...
        if text_21.status == STARTED:
            # update params
            pass
        
        # *key_resp_6* updates
        waitOnFlip = False
        
        # if key_resp_6 is starting this frame...
        if key_resp_6.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_6.frameNStart = frameN  # exact frame index
            key_resp_6.tStart = t  # local t and not account for scr refresh
            key_resp_6.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_6, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp_6.started')
            # update status
            key_resp_6.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_6.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_6.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_6.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_6.getKeys(keyList=['1'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_6_allKeys.extend(theseKeys)
            if len(_key_resp_6_allKeys):
                key_resp_6.keys = _key_resp_6_allKeys[-1].name  # just the last key pressed
                key_resp_6.rt = _key_resp_6_allKeys[-1].rt
                key_resp_6.duration = _key_resp_6_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Instruc_Main.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Instruc_Main.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instruc_Main" ---
    for thisComponent in Instruc_Main.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instruc_Main
    Instruc_Main.tStop = globalClock.getTime(format='float')
    Instruc_Main.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instruc_Main.stopped', Instruc_Main.tStop)
    # Run 'End Routine' code from code_7
    instructEnd=globalClock.getTime()
    thisExp.addData("instructEnd", instructEnd)
    instructDur=instructEnd-instructStart
    thisExp.addData("instructDur", instructDur)
    # check responses
    if key_resp_6.keys in ['', [], None]:  # No response was made
        key_resp_6.keys = None
    thisExp.addData('key_resp_6.keys',key_resp_6.keys)
    if key_resp_6.keys != None:  # we had a response
        thisExp.addData('key_resp_6.rt', key_resp_6.rt)
        thisExp.addData('key_resp_6.duration', key_resp_6.duration)
    thisExp.nextEntry()
    # the Routine "Instruc_Main" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trial_loop_3 = data.TrialHandler2(
        name='trial_loop_3',
        nReps=144.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
    )
    thisExp.addLoop(trial_loop_3)  # add the loop to the experiment
    thisTrial_loop_3 = trial_loop_3.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_loop_3.rgb)
    if thisTrial_loop_3 != None:
        for paramName in thisTrial_loop_3:
            globals()[paramName] = thisTrial_loop_3[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial_loop_3 in trial_loop_3:
        currentLoop = trial_loop_3
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_loop_3.rgb)
        if thisTrial_loop_3 != None:
            for paramName in thisTrial_loop_3:
                globals()[paramName] = thisTrial_loop_3[paramName]
        
        # --- Prepare to start Routine "fixation" ---
        # create an object to store info about Routine fixation
        fixation = data.Routine(
            name='fixation',
            components=[fixa],
        )
        fixation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        fixa.setText('+')
        # store start times for fixation
        fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fixation.tStart = globalClock.getTime(format='float')
        fixation.status = STARTED
        thisExp.addData('fixation.started', fixation.tStart)
        # keep track of which components have finished
        fixationComponents = fixation.components
        for thisComponent in fixation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fixation" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_3, data.TrialHandler2) and thisTrial_loop_3.thisN != trial_loop_3.thisTrial.thisN:
            continueRoutine = False
        fixation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixa* updates
            
            # if fixa is starting this frame...
            if fixa.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixa.frameNStart = frameN  # exact frame index
                fixa.tStart = t  # local t and not account for scr refresh
                fixa.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixa, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixa.started')
                # update status
                fixa.status = STARTED
                fixa.setAutoDraw(True)
            
            # if fixa is active this frame...
            if fixa.status == STARTED:
                # update params
                pass
            
            # if fixa is stopping this frame...
            if fixa.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixa.tStartRefresh + Beat-frameTolerance:
                    # keep track of stop time/frame for later
                    fixa.tStop = t  # not accounting for scr refresh
                    fixa.tStopRefresh = tThisFlipGlobal  # on global time
                    fixa.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixa.stopped')
                    # update status
                    fixa.status = FINISHED
                    fixa.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fixation.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fixation" ---
        for thisComponent in fixation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fixation
        fixation.tStop = globalClock.getTime(format='float')
        fixation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fixation.stopped', fixation.tStop)
        # the Routine "fixation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "stud_3" ---
        # create an object to store info about Routine stud_3
        stud_3 = data.Routine(
            name='stud_3',
            components=[text_26, text_27, text_28, text_29, polygon_study_trial_3],
        )
        stud_3.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from Choose_Sequence_3
        this_trial = trials_list3[trial_loop_3.thisN]
        study_list = ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]
        studyString1 = study_list[this_trial[0]]
        studyString2 = study_list[this_trial[1]]
        studyString3 = study_list[this_trial[2]]
        studyString4 = study_list[this_trial[3]]
        
        text_26.setText(studyString1)
        text_27.setText(studyString2)
        text_28.setText(studyString3)
        text_29.setText(studyString4)
        # Run 'Begin Routine' code from code_9
        trialStart=globalClock.getTime()
        thisExp.addData("trialStart",trialStart)
        # store start times for stud_3
        stud_3.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        stud_3.tStart = globalClock.getTime(format='float')
        stud_3.status = STARTED
        thisExp.addData('stud_3.started', stud_3.tStart)
        stud_3.maxDuration = None
        # keep track of which components have finished
        stud_3Components = stud_3.components
        for thisComponent in stud_3.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "stud_3" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_3, data.TrialHandler2) and thisTrial_loop_3.thisN != trial_loop_3.thisTrial.thisN:
            continueRoutine = False
        stud_3.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 2.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_26* updates
            
            # if text_26 is starting this frame...
            if text_26.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_26.frameNStart = frameN  # exact frame index
                text_26.tStart = t  # local t and not account for scr refresh
                text_26.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_26, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_26.started')
                # update status
                text_26.status = STARTED
                text_26.setAutoDraw(True)
            
            # if text_26 is active this frame...
            if text_26.status == STARTED:
                # update params
                pass
            
            # if text_26 is stopping this frame...
            if text_26.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_26.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_26.tStop = t  # not accounting for scr refresh
                    text_26.tStopRefresh = tThisFlipGlobal  # on global time
                    text_26.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_26.stopped')
                    # update status
                    text_26.status = FINISHED
                    text_26.setAutoDraw(False)
            
            # *text_27* updates
            
            # if text_27 is starting this frame...
            if text_27.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_27.frameNStart = frameN  # exact frame index
                text_27.tStart = t  # local t and not account for scr refresh
                text_27.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_27, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_27.started')
                # update status
                text_27.status = STARTED
                text_27.setAutoDraw(True)
            
            # if text_27 is active this frame...
            if text_27.status == STARTED:
                # update params
                pass
            
            # if text_27 is stopping this frame...
            if text_27.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_27.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    text_27.tStop = t  # not accounting for scr refresh
                    text_27.tStopRefresh = tThisFlipGlobal  # on global time
                    text_27.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_27.stopped')
                    # update status
                    text_27.status = FINISHED
                    text_27.setAutoDraw(False)
            
            # *text_28* updates
            
            # if text_28 is starting this frame...
            if text_28.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_28.frameNStart = frameN  # exact frame index
                text_28.tStart = t  # local t and not account for scr refresh
                text_28.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_28, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_28.started')
                # update status
                text_28.status = STARTED
                text_28.setAutoDraw(True)
            
            # if text_28 is active this frame...
            if text_28.status == STARTED:
                # update params
                pass
            
            # if text_28 is stopping this frame...
            if text_28.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_28.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_28.tStop = t  # not accounting for scr refresh
                    text_28.tStopRefresh = tThisFlipGlobal  # on global time
                    text_28.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_28.stopped')
                    # update status
                    text_28.status = FINISHED
                    text_28.setAutoDraw(False)
            
            # *text_29* updates
            
            # if text_29 is starting this frame...
            if text_29.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_29.frameNStart = frameN  # exact frame index
                text_29.tStart = t  # local t and not account for scr refresh
                text_29.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_29, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_29.started')
                # update status
                text_29.status = STARTED
                text_29.setAutoDraw(True)
            
            # if text_29 is active this frame...
            if text_29.status == STARTED:
                # update params
                pass
            
            # if text_29 is stopping this frame...
            if text_29.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_29.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_29.tStop = t  # not accounting for scr refresh
                    text_29.tStopRefresh = tThisFlipGlobal  # on global time
                    text_29.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_29.stopped')
                    # update status
                    text_29.status = FINISHED
                    text_29.setAutoDraw(False)
            
            # *polygon_study_trial_3* updates
            
            # if polygon_study_trial_3 is starting this frame...
            if polygon_study_trial_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon_study_trial_3.frameNStart = frameN  # exact frame index
                polygon_study_trial_3.tStart = t  # local t and not account for scr refresh
                polygon_study_trial_3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon_study_trial_3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'polygon_study_trial_3.started')
                # update status
                polygon_study_trial_3.status = STARTED
                polygon_study_trial_3.setAutoDraw(True)
            
            # if polygon_study_trial_3 is active this frame...
            if polygon_study_trial_3.status == STARTED:
                # update params
                pass
            
            # if polygon_study_trial_3 is stopping this frame...
            if polygon_study_trial_3.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > polygon_study_trial_3.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    polygon_study_trial_3.tStop = t  # not accounting for scr refresh
                    polygon_study_trial_3.tStopRefresh = tThisFlipGlobal  # on global time
                    polygon_study_trial_3.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'polygon_study_trial_3.stopped')
                    # update status
                    polygon_study_trial_3.status = FINISHED
                    polygon_study_trial_3.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                stud_3.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in stud_3.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "stud_3" ---
        for thisComponent in stud_3.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for stud_3
        stud_3.tStop = globalClock.getTime(format='float')
        stud_3.tStopRefresh = tThisFlipGlobal
        thisExp.addData('stud_3.stopped', stud_3.tStop)
        # Run 'End Routine' code from Choose_Sequence_3
        thisExp.addData('studyString1', studyString1)
        thisExp.addData('studyString2', studyString2)
        thisExp.addData('studyString3', studyString3)
        thisExp.addData('studyString4', studyString4)
        
        # optional but often useful
        thisExp.addData('studyString', 
                        studyString1 + studyString2 + studyString3 + studyString4)
        # Run 'End Routine' code from code_9
        trialEnd=globalClock.getTime()
        thisExp.addData("trialEnd", trialEnd)
        trialDur=trialEnd-trialStart
        thisExp.addData("trialDur", trialDur)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if stud_3.maxDurationReached:
            routineTimer.addTime(-stud_3.maxDuration)
        elif stud_3.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-2.000000)
        
        # --- Prepare to start Routine "fixation" ---
        # create an object to store info about Routine fixation
        fixation = data.Routine(
            name='fixation',
            components=[fixa],
        )
        fixation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        fixa.setText('+')
        # store start times for fixation
        fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fixation.tStart = globalClock.getTime(format='float')
        fixation.status = STARTED
        thisExp.addData('fixation.started', fixation.tStart)
        # keep track of which components have finished
        fixationComponents = fixation.components
        for thisComponent in fixation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fixation" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_3, data.TrialHandler2) and thisTrial_loop_3.thisN != trial_loop_3.thisTrial.thisN:
            continueRoutine = False
        fixation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixa* updates
            
            # if fixa is starting this frame...
            if fixa.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixa.frameNStart = frameN  # exact frame index
                fixa.tStart = t  # local t and not account for scr refresh
                fixa.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixa, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixa.started')
                # update status
                fixa.status = STARTED
                fixa.setAutoDraw(True)
            
            # if fixa is active this frame...
            if fixa.status == STARTED:
                # update params
                pass
            
            # if fixa is stopping this frame...
            if fixa.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixa.tStartRefresh + Beat-frameTolerance:
                    # keep track of stop time/frame for later
                    fixa.tStop = t  # not accounting for scr refresh
                    fixa.tStopRefresh = tThisFlipGlobal  # on global time
                    fixa.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixa.stopped')
                    # update status
                    fixa.status = FINISHED
                    fixa.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fixation.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fixation" ---
        for thisComponent in fixation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fixation
        fixation.tStop = globalClock.getTime(format='float')
        fixation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fixation.stopped', fixation.tStop)
        # the Routine "fixation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "tes_3" ---
        # create an object to store info about Routine tes_3
        tes_3 = data.Routine(
            name='tes_3',
            components=[text_35, key_resp_8, polygon2_3],
        )
        tes_3.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from Choose_Test_3
        letter_list = ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]
        testItem = letter_list[test_list3[trial_loop_3.thisN]]
        # Run 'Begin Routine' code from code_13
        if CorrectAnswer == 2:    # target — letter present
            fillColor = "gray"
        else:                     # lure — letter absent
            fillColor = "red"
        # Run 'Begin Routine' code from code_14
        trialStart=globalClock.getTime()
        thisExp.addData("trialStart_test",trialStart)
        text_35.setText(testItem)
        # create starting attributes for key_resp_8
        key_resp_8.keys = []
        key_resp_8.rt = []
        _key_resp_8_allKeys = []
        # store start times for tes_3
        tes_3.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        tes_3.tStart = globalClock.getTime(format='float')
        tes_3.status = STARTED
        thisExp.addData('tes_3.started', tes_3.tStart)
        tes_3.maxDuration = None
        # keep track of which components have finished
        tes_3Components = tes_3.components
        for thisComponent in tes_3.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "tes_3" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_3, data.TrialHandler2) and thisTrial_loop_3.thisN != trial_loop_3.thisTrial.thisN:
            continueRoutine = False
        tes_3.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 3.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_35* updates
            
            # if text_35 is starting this frame...
            if text_35.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_35.frameNStart = frameN  # exact frame index
                text_35.tStart = t  # local t and not account for scr refresh
                text_35.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_35, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_35.started')
                # update status
                text_35.status = STARTED
                text_35.setAutoDraw(True)
            
            # if text_35 is active this frame...
            if text_35.status == STARTED:
                # update params
                pass
            
            # if text_35 is stopping this frame...
            if text_35.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_35.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_35.tStop = t  # not accounting for scr refresh
                    text_35.tStopRefresh = tThisFlipGlobal  # on global time
                    text_35.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_35.stopped')
                    # update status
                    text_35.status = FINISHED
                    text_35.setAutoDraw(False)
            
            # *key_resp_8* updates
            waitOnFlip = False
            
            # if key_resp_8 is starting this frame...
            if key_resp_8.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_8.frameNStart = frameN  # exact frame index
                key_resp_8.tStart = t  # local t and not account for scr refresh
                key_resp_8.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_8, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_8.started')
                # update status
                key_resp_8.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_8.clock.reset)  # t=0 on next screen flip
            
            # if key_resp_8 is stopping this frame...
            if key_resp_8.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > key_resp_8.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    key_resp_8.tStop = t  # not accounting for scr refresh
                    key_resp_8.tStopRefresh = tThisFlipGlobal  # on global time
                    key_resp_8.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_8.stopped')
                    # update status
                    key_resp_8.status = FINISHED
                    key_resp_8.status = FINISHED
            if key_resp_8.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_8.getKeys(keyList=['1','2'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_8_allKeys.extend(theseKeys)
                if len(_key_resp_8_allKeys):
                    key_resp_8.keys = _key_resp_8_allKeys[-1].name  # just the last key pressed
                    key_resp_8.rt = _key_resp_8_allKeys[-1].rt
                    key_resp_8.duration = _key_resp_8_allKeys[-1].duration
                    # was this correct?
                    correct_key = '1' if CorrectAnswer == 2 else '2'
                    if key_resp_8.keys == correct_key:
                        key_resp_8.corr = 1
                    else:
                        key_resp_8.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # *polygon2_3* updates
            
            # if polygon2_3 is starting this frame...
            if polygon2_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon2_3.frameNStart = frameN  # exact frame index
                polygon2_3.tStart = t  # local t and not account for scr refresh
                polygon2_3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon2_3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'polygon2_3.started')
                # update status
                polygon2_3.status = STARTED
                polygon2_3.setAutoDraw(True)
            
            # if polygon2_3 is active this frame...
            if polygon2_3.status == STARTED:
                # update params
                polygon2_3.setFillColor(fillColor, log=False)
                polygon2_3.setLineColor('', log=False)
            
            # if polygon2_3 is stopping this frame...
            if polygon2_3.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > polygon2_3.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    polygon2_3.tStop = t  # not accounting for scr refresh
                    polygon2_3.tStopRefresh = tThisFlipGlobal  # on global time
                    polygon2_3.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'polygon2_3.stopped')
                    # update status
                    polygon2_3.status = FINISHED
                    polygon2_3.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                tes_3.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in tes_3.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "tes_3" ---
        for thisComponent in tes_3.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for tes_3
        tes_3.tStop = globalClock.getTime(format='float')
        tes_3.tStopRefresh = tThisFlipGlobal
        thisExp.addData('tes_3.stopped', tes_3.tStop)
        # Run 'End Routine' code from Choose_Test_3
        thisExp.addData('testItem', testItem)
        # Run 'End Routine' code from code_14
        trialEnd=globalClock.getTime()
        thisExp.addData("trialEnd_test", trialEnd)
        trialDur=trialEnd-trialStart
        thisExp.addData("trialDur_test", trialDur)
        # check responses
        if key_resp_8.keys in ['', [], None]:  # No response was made
            key_resp_8.keys = None
            # was no response the correct answer?!
            if str(CorrectAnswer).lower() == 'none':
               key_resp_8.corr = 1;  # correct non-response
            else:
               key_resp_8.corr = 0;  # failed to respond (incorrectly)
        # store data for trial_loop_3 (TrialHandler)
        trial_loop_3.addData('key_resp_8.keys',key_resp_8.keys)
        trial_loop_3.addData('key_resp_8.corr', key_resp_8.corr)
        if key_resp_8.keys != None:  # we had a response
            trial_loop_3.addData('key_resp_8.rt', key_resp_8.rt)
            trial_loop_3.addData('key_resp_8.duration', key_resp_8.duration)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if tes_3.maxDurationReached:
            routineTimer.addTime(-tes_3.maxDuration)
        elif tes_3.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-3.000000)
        
        # --- Prepare to start Routine "black" ---
        # create an object to store info about Routine black
        black = data.Routine(
            name='black',
            components=[text_20],
        )
        black.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for black
        black.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        black.tStart = globalClock.getTime(format='float')
        black.status = STARTED
        thisExp.addData('black.started', black.tStart)
        black.maxDuration = None
        # keep track of which components have finished
        blackComponents = black.components
        for thisComponent in black.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "black" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_3, data.TrialHandler2) and thisTrial_loop_3.thisN != trial_loop_3.thisTrial.thisN:
            continueRoutine = False
        black.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.8:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_20* updates
            
            # if text_20 is starting this frame...
            if text_20.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_20.frameNStart = frameN  # exact frame index
                text_20.tStart = t  # local t and not account for scr refresh
                text_20.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_20, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_20.started')
                # update status
                text_20.status = STARTED
                text_20.setAutoDraw(True)
            
            # if text_20 is active this frame...
            if text_20.status == STARTED:
                # update params
                pass
            
            # if text_20 is stopping this frame...
            if text_20.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_20.tStartRefresh + .8-frameTolerance:
                    # keep track of stop time/frame for later
                    text_20.tStop = t  # not accounting for scr refresh
                    text_20.tStopRefresh = tThisFlipGlobal  # on global time
                    text_20.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_20.stopped')
                    # update status
                    text_20.status = FINISHED
                    text_20.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                black.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in black.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "black" ---
        for thisComponent in black.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for black
        black.tStop = globalClock.getTime(format='float')
        black.tStopRefresh = tThisFlipGlobal
        thisExp.addData('black.stopped', black.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if black.maxDurationReached:
            routineTimer.addTime(-black.maxDuration)
        elif black.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.800000)
        thisExp.nextEntry()
        
    # completed 144.0 repeats of 'trial_loop_3'
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    # get names of stimulus parameters
    if trial_loop_3.trialList in ([], [None], None):
        params = []
    else:
        params = trial_loop_3.trialList[0].keys()
    # save data for this loop
    trial_loop_3.saveAsExcel(filename + '.xlsx', sheetName='trial_loop_3',
        stimOut=params,
        dataOut=['n','all_mean','all_std', 'all_raw'])
    trial_loop_3.saveAsText(filename + 'trial_loop_3.csv', delim=',',
        stimOut=params,
        dataOut=['n','all_mean','all_std', 'all_raw'])
    
    # --- Prepare to start Routine "break_now" ---
    # create an object to store info about Routine break_now
    break_now = data.Routine(
        name='break_now',
        components=[text_7, text_8, text_9, text_10, text_11, text_12, text_13, text_14, text_15, text_16],
    )
    break_now.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for break_now
    break_now.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    break_now.tStart = globalClock.getTime(format='float')
    break_now.status = STARTED
    thisExp.addData('break_now.started', break_now.tStart)
    break_now.maxDuration = None
    # keep track of which components have finished
    break_nowComponents = break_now.components
    for thisComponent in break_now.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "break_now" ---
    break_now.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 10.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_7* updates
        
        # if text_7 is starting this frame...
        if text_7.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_7.frameNStart = frameN  # exact frame index
            text_7.tStart = t  # local t and not account for scr refresh
            text_7.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_7, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_7.started')
            # update status
            text_7.status = STARTED
            text_7.setAutoDraw(True)
        
        # if text_7 is active this frame...
        if text_7.status == STARTED:
            # update params
            pass
        
        # if text_7 is stopping this frame...
        if text_7.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_7.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_7.tStop = t  # not accounting for scr refresh
                text_7.tStopRefresh = tThisFlipGlobal  # on global time
                text_7.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_7.stopped')
                # update status
                text_7.status = FINISHED
                text_7.setAutoDraw(False)
        
        # *text_8* updates
        
        # if text_8 is starting this frame...
        if text_8.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
            # keep track of start time/frame for later
            text_8.frameNStart = frameN  # exact frame index
            text_8.tStart = t  # local t and not account for scr refresh
            text_8.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_8, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_8.started')
            # update status
            text_8.status = STARTED
            text_8.setAutoDraw(True)
        
        # if text_8 is active this frame...
        if text_8.status == STARTED:
            # update params
            pass
        
        # if text_8 is stopping this frame...
        if text_8.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_8.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_8.tStop = t  # not accounting for scr refresh
                text_8.tStopRefresh = tThisFlipGlobal  # on global time
                text_8.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_8.stopped')
                # update status
                text_8.status = FINISHED
                text_8.setAutoDraw(False)
        
        # *text_9* updates
        
        # if text_9 is starting this frame...
        if text_9.status == NOT_STARTED and tThisFlip >= 2-frameTolerance:
            # keep track of start time/frame for later
            text_9.frameNStart = frameN  # exact frame index
            text_9.tStart = t  # local t and not account for scr refresh
            text_9.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_9, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_9.started')
            # update status
            text_9.status = STARTED
            text_9.setAutoDraw(True)
        
        # if text_9 is active this frame...
        if text_9.status == STARTED:
            # update params
            pass
        
        # if text_9 is stopping this frame...
        if text_9.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_9.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_9.tStop = t  # not accounting for scr refresh
                text_9.tStopRefresh = tThisFlipGlobal  # on global time
                text_9.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_9.stopped')
                # update status
                text_9.status = FINISHED
                text_9.setAutoDraw(False)
        
        # *text_10* updates
        
        # if text_10 is starting this frame...
        if text_10.status == NOT_STARTED and tThisFlip >= 3-frameTolerance:
            # keep track of start time/frame for later
            text_10.frameNStart = frameN  # exact frame index
            text_10.tStart = t  # local t and not account for scr refresh
            text_10.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_10, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_10.started')
            # update status
            text_10.status = STARTED
            text_10.setAutoDraw(True)
        
        # if text_10 is active this frame...
        if text_10.status == STARTED:
            # update params
            pass
        
        # if text_10 is stopping this frame...
        if text_10.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_10.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_10.tStop = t  # not accounting for scr refresh
                text_10.tStopRefresh = tThisFlipGlobal  # on global time
                text_10.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_10.stopped')
                # update status
                text_10.status = FINISHED
                text_10.setAutoDraw(False)
        
        # *text_11* updates
        
        # if text_11 is starting this frame...
        if text_11.status == NOT_STARTED and tThisFlip >= 4-frameTolerance:
            # keep track of start time/frame for later
            text_11.frameNStart = frameN  # exact frame index
            text_11.tStart = t  # local t and not account for scr refresh
            text_11.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_11, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_11.started')
            # update status
            text_11.status = STARTED
            text_11.setAutoDraw(True)
        
        # if text_11 is active this frame...
        if text_11.status == STARTED:
            # update params
            pass
        
        # if text_11 is stopping this frame...
        if text_11.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_11.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_11.tStop = t  # not accounting for scr refresh
                text_11.tStopRefresh = tThisFlipGlobal  # on global time
                text_11.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_11.stopped')
                # update status
                text_11.status = FINISHED
                text_11.setAutoDraw(False)
        
        # *text_12* updates
        
        # if text_12 is starting this frame...
        if text_12.status == NOT_STARTED and tThisFlip >= 5-frameTolerance:
            # keep track of start time/frame for later
            text_12.frameNStart = frameN  # exact frame index
            text_12.tStart = t  # local t and not account for scr refresh
            text_12.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_12, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_12.started')
            # update status
            text_12.status = STARTED
            text_12.setAutoDraw(True)
        
        # if text_12 is active this frame...
        if text_12.status == STARTED:
            # update params
            pass
        
        # if text_12 is stopping this frame...
        if text_12.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_12.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_12.tStop = t  # not accounting for scr refresh
                text_12.tStopRefresh = tThisFlipGlobal  # on global time
                text_12.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_12.stopped')
                # update status
                text_12.status = FINISHED
                text_12.setAutoDraw(False)
        # Run 'Each Frame' code from code
        if trial_loop_1.thisTrialN not in [29,59,89,119,149,179,209,239,269]:
            continueRoutine=False
        
        # *text_13* updates
        
        # if text_13 is starting this frame...
        if text_13.status == NOT_STARTED and tThisFlip >= 6-frameTolerance:
            # keep track of start time/frame for later
            text_13.frameNStart = frameN  # exact frame index
            text_13.tStart = t  # local t and not account for scr refresh
            text_13.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_13, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_13.started')
            # update status
            text_13.status = STARTED
            text_13.setAutoDraw(True)
        
        # if text_13 is active this frame...
        if text_13.status == STARTED:
            # update params
            pass
        
        # if text_13 is stopping this frame...
        if text_13.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_13.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_13.tStop = t  # not accounting for scr refresh
                text_13.tStopRefresh = tThisFlipGlobal  # on global time
                text_13.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_13.stopped')
                # update status
                text_13.status = FINISHED
                text_13.setAutoDraw(False)
        
        # *text_14* updates
        
        # if text_14 is starting this frame...
        if text_14.status == NOT_STARTED and tThisFlip >= 7-frameTolerance:
            # keep track of start time/frame for later
            text_14.frameNStart = frameN  # exact frame index
            text_14.tStart = t  # local t and not account for scr refresh
            text_14.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_14, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_14.started')
            # update status
            text_14.status = STARTED
            text_14.setAutoDraw(True)
        
        # if text_14 is active this frame...
        if text_14.status == STARTED:
            # update params
            pass
        
        # if text_14 is stopping this frame...
        if text_14.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_14.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_14.tStop = t  # not accounting for scr refresh
                text_14.tStopRefresh = tThisFlipGlobal  # on global time
                text_14.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_14.stopped')
                # update status
                text_14.status = FINISHED
                text_14.setAutoDraw(False)
        
        # *text_15* updates
        
        # if text_15 is starting this frame...
        if text_15.status == NOT_STARTED and tThisFlip >= 8-frameTolerance:
            # keep track of start time/frame for later
            text_15.frameNStart = frameN  # exact frame index
            text_15.tStart = t  # local t and not account for scr refresh
            text_15.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_15, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_15.started')
            # update status
            text_15.status = STARTED
            text_15.setAutoDraw(True)
        
        # if text_15 is active this frame...
        if text_15.status == STARTED:
            # update params
            pass
        
        # if text_15 is stopping this frame...
        if text_15.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_15.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_15.tStop = t  # not accounting for scr refresh
                text_15.tStopRefresh = tThisFlipGlobal  # on global time
                text_15.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_15.stopped')
                # update status
                text_15.status = FINISHED
                text_15.setAutoDraw(False)
        
        # *text_16* updates
        
        # if text_16 is starting this frame...
        if text_16.status == NOT_STARTED and tThisFlip >= 9-frameTolerance:
            # keep track of start time/frame for later
            text_16.frameNStart = frameN  # exact frame index
            text_16.tStart = t  # local t and not account for scr refresh
            text_16.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_16, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_16.started')
            # update status
            text_16.status = STARTED
            text_16.setAutoDraw(True)
        
        # if text_16 is active this frame...
        if text_16.status == STARTED:
            # update params
            pass
        
        # if text_16 is stopping this frame...
        if text_16.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_16.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_16.tStop = t  # not accounting for scr refresh
                text_16.tStopRefresh = tThisFlipGlobal  # on global time
                text_16.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_16.stopped')
                # update status
                text_16.status = FINISHED
                text_16.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break_now.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in break_now.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "break_now" ---
    for thisComponent in break_now.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for break_now
    break_now.tStop = globalClock.getTime(format='float')
    break_now.tStopRefresh = tThisFlipGlobal
    thisExp.addData('break_now.stopped', break_now.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if break_now.maxDurationReached:
        routineTimer.addTime(-break_now.maxDuration)
    elif break_now.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-10.000000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "Rest" ---
    # create an object to store info about Routine Rest
    Rest = data.Routine(
        name='Rest',
        components=[text_18, key_resp_4],
    )
    Rest.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_5
    timerStarted = True
    beginTime=globalClock.getTime()
    instructStart=globalClock.getTime()-beginTime
    thisExp.addData("instructStart",0)
    # create starting attributes for key_resp_4
    key_resp_4.keys = []
    key_resp_4.rt = []
    _key_resp_4_allKeys = []
    # store start times for Rest
    Rest.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Rest.tStart = globalClock.getTime(format='float')
    Rest.status = STARTED
    thisExp.addData('Rest.started', Rest.tStart)
    Rest.maxDuration = None
    # keep track of which components have finished
    RestComponents = Rest.components
    for thisComponent in Rest.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Rest" ---
    Rest.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_18* updates
        
        # if text_18 is starting this frame...
        if text_18.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_18.frameNStart = frameN  # exact frame index
            text_18.tStart = t  # local t and not account for scr refresh
            text_18.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_18, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_18.started')
            # update status
            text_18.status = STARTED
            text_18.setAutoDraw(True)
        
        # if text_18 is active this frame...
        if text_18.status == STARTED:
            # update params
            pass
        
        # *key_resp_4* updates
        waitOnFlip = False
        
        # if key_resp_4 is starting this frame...
        if key_resp_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_4.frameNStart = frameN  # exact frame index
            key_resp_4.tStart = t  # local t and not account for scr refresh
            key_resp_4.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_4, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp_4.started')
            # update status
            key_resp_4.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_4.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_4.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_4.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_4.getKeys(keyList=['1'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_4_allKeys.extend(theseKeys)
            if len(_key_resp_4_allKeys):
                key_resp_4.keys = _key_resp_4_allKeys[-1].name  # just the last key pressed
                key_resp_4.rt = _key_resp_4_allKeys[-1].rt
                key_resp_4.duration = _key_resp_4_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Rest.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Rest.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Rest" ---
    for thisComponent in Rest.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Rest
    Rest.tStop = globalClock.getTime(format='float')
    Rest.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Rest.stopped', Rest.tStop)
    # Run 'End Routine' code from code_5
    instructEnd=globalClock.getTime()
    thisExp.addData("instructEnd", instructEnd)
    instructDur=instructEnd-instructStart
    thisExp.addData("instructDur", instructDur)
    # check responses
    if key_resp_4.keys in ['', [], None]:  # No response was made
        key_resp_4.keys = None
    thisExp.addData('key_resp_4.keys',key_resp_4.keys)
    if key_resp_4.keys != None:  # we had a response
        thisExp.addData('key_resp_4.rt', key_resp_4.rt)
        thisExp.addData('key_resp_4.duration', key_resp_4.duration)
    thisExp.nextEntry()
    # the Routine "Rest" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "Instruc_Main" ---
    # create an object to store info about Routine Instruc_Main
    Instruc_Main = data.Routine(
        name='Instruc_Main',
        components=[text_21, key_resp_6],
    )
    Instruc_Main.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_7
    timerStarted = True
    beginTime=globalClock.getTime()
    instructStart=globalClock.getTime()-beginTime
    thisExp.addData("instructStart",0)
    # create starting attributes for key_resp_6
    key_resp_6.keys = []
    key_resp_6.rt = []
    _key_resp_6_allKeys = []
    # store start times for Instruc_Main
    Instruc_Main.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instruc_Main.tStart = globalClock.getTime(format='float')
    Instruc_Main.status = STARTED
    thisExp.addData('Instruc_Main.started', Instruc_Main.tStart)
    Instruc_Main.maxDuration = None
    # keep track of which components have finished
    Instruc_MainComponents = Instruc_Main.components
    for thisComponent in Instruc_Main.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instruc_Main" ---
    Instruc_Main.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_21* updates
        
        # if text_21 is starting this frame...
        if text_21.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_21.frameNStart = frameN  # exact frame index
            text_21.tStart = t  # local t and not account for scr refresh
            text_21.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_21, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_21.started')
            # update status
            text_21.status = STARTED
            text_21.setAutoDraw(True)
        
        # if text_21 is active this frame...
        if text_21.status == STARTED:
            # update params
            pass
        
        # *key_resp_6* updates
        waitOnFlip = False
        
        # if key_resp_6 is starting this frame...
        if key_resp_6.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_6.frameNStart = frameN  # exact frame index
            key_resp_6.tStart = t  # local t and not account for scr refresh
            key_resp_6.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_6, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp_6.started')
            # update status
            key_resp_6.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_6.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_6.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_6.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_6.getKeys(keyList=['1'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_6_allKeys.extend(theseKeys)
            if len(_key_resp_6_allKeys):
                key_resp_6.keys = _key_resp_6_allKeys[-1].name  # just the last key pressed
                key_resp_6.rt = _key_resp_6_allKeys[-1].rt
                key_resp_6.duration = _key_resp_6_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            Instruc_Main.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Instruc_Main.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instruc_Main" ---
    for thisComponent in Instruc_Main.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instruc_Main
    Instruc_Main.tStop = globalClock.getTime(format='float')
    Instruc_Main.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instruc_Main.stopped', Instruc_Main.tStop)
    # Run 'End Routine' code from code_7
    instructEnd=globalClock.getTime()
    thisExp.addData("instructEnd", instructEnd)
    instructDur=instructEnd-instructStart
    thisExp.addData("instructDur", instructDur)
    # check responses
    if key_resp_6.keys in ['', [], None]:  # No response was made
        key_resp_6.keys = None
    thisExp.addData('key_resp_6.keys',key_resp_6.keys)
    if key_resp_6.keys != None:  # we had a response
        thisExp.addData('key_resp_6.rt', key_resp_6.rt)
        thisExp.addData('key_resp_6.duration', key_resp_6.duration)
    thisExp.nextEntry()
    # the Routine "Instruc_Main" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trial_loop_4 = data.TrialHandler2(
        name='trial_loop_4',
        nReps=144.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
    )
    thisExp.addLoop(trial_loop_4)  # add the loop to the experiment
    thisTrial_loop_4 = trial_loop_4.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_loop_4.rgb)
    if thisTrial_loop_4 != None:
        for paramName in thisTrial_loop_4:
            globals()[paramName] = thisTrial_loop_4[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial_loop_4 in trial_loop_4:
        currentLoop = trial_loop_4
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_loop_4.rgb)
        if thisTrial_loop_4 != None:
            for paramName in thisTrial_loop_4:
                globals()[paramName] = thisTrial_loop_4[paramName]
        
        # --- Prepare to start Routine "fixation" ---
        # create an object to store info about Routine fixation
        fixation = data.Routine(
            name='fixation',
            components=[fixa],
        )
        fixation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        fixa.setText('+')
        # store start times for fixation
        fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fixation.tStart = globalClock.getTime(format='float')
        fixation.status = STARTED
        thisExp.addData('fixation.started', fixation.tStart)
        # keep track of which components have finished
        fixationComponents = fixation.components
        for thisComponent in fixation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fixation" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_4, data.TrialHandler2) and thisTrial_loop_4.thisN != trial_loop_4.thisTrial.thisN:
            continueRoutine = False
        fixation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixa* updates
            
            # if fixa is starting this frame...
            if fixa.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixa.frameNStart = frameN  # exact frame index
                fixa.tStart = t  # local t and not account for scr refresh
                fixa.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixa, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixa.started')
                # update status
                fixa.status = STARTED
                fixa.setAutoDraw(True)
            
            # if fixa is active this frame...
            if fixa.status == STARTED:
                # update params
                pass
            
            # if fixa is stopping this frame...
            if fixa.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixa.tStartRefresh + Beat-frameTolerance:
                    # keep track of stop time/frame for later
                    fixa.tStop = t  # not accounting for scr refresh
                    fixa.tStopRefresh = tThisFlipGlobal  # on global time
                    fixa.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixa.stopped')
                    # update status
                    fixa.status = FINISHED
                    fixa.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fixation.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fixation" ---
        for thisComponent in fixation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fixation
        fixation.tStop = globalClock.getTime(format='float')
        fixation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fixation.stopped', fixation.tStop)
        # the Routine "fixation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "stud_4" ---
        # create an object to store info about Routine stud_4
        stud_4 = data.Routine(
            name='stud_4',
            components=[text_30, text_31, text_32, text_33, polygon1_4],
        )
        stud_4.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from Choose_Sequence_4
        this_trial = trials_list4[trial_loop_4.thisN]
        study_list = ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]
        studyString1 = study_list[this_trial[0]]
        studyString2 = study_list[this_trial[1]]
        studyString3 = study_list[this_trial[2]]
        studyString4 = study_list[this_trial[3]]
        
        text_30.setText(studyString1)
        text_31.setText(studyString2)
        text_32.setText(studyString3)
        text_33.setText(studyString4)
        # Run 'Begin Routine' code from code_10
        trialStart=globalClock.getTime()
        thisExp.addData("trialStart",trialStart)
        # store start times for stud_4
        stud_4.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        stud_4.tStart = globalClock.getTime(format='float')
        stud_4.status = STARTED
        thisExp.addData('stud_4.started', stud_4.tStart)
        stud_4.maxDuration = None
        # keep track of which components have finished
        stud_4Components = stud_4.components
        for thisComponent in stud_4.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "stud_4" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_4, data.TrialHandler2) and thisTrial_loop_4.thisN != trial_loop_4.thisTrial.thisN:
            continueRoutine = False
        stud_4.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 2.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_30* updates
            
            # if text_30 is starting this frame...
            if text_30.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_30.frameNStart = frameN  # exact frame index
                text_30.tStart = t  # local t and not account for scr refresh
                text_30.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_30, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_30.started')
                # update status
                text_30.status = STARTED
                text_30.setAutoDraw(True)
            
            # if text_30 is active this frame...
            if text_30.status == STARTED:
                # update params
                pass
            
            # if text_30 is stopping this frame...
            if text_30.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_30.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_30.tStop = t  # not accounting for scr refresh
                    text_30.tStopRefresh = tThisFlipGlobal  # on global time
                    text_30.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_30.stopped')
                    # update status
                    text_30.status = FINISHED
                    text_30.setAutoDraw(False)
            
            # *text_31* updates
            
            # if text_31 is starting this frame...
            if text_31.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_31.frameNStart = frameN  # exact frame index
                text_31.tStart = t  # local t and not account for scr refresh
                text_31.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_31, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_31.started')
                # update status
                text_31.status = STARTED
                text_31.setAutoDraw(True)
            
            # if text_31 is active this frame...
            if text_31.status == STARTED:
                # update params
                pass
            
            # if text_31 is stopping this frame...
            if text_31.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_31.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    text_31.tStop = t  # not accounting for scr refresh
                    text_31.tStopRefresh = tThisFlipGlobal  # on global time
                    text_31.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_31.stopped')
                    # update status
                    text_31.status = FINISHED
                    text_31.setAutoDraw(False)
            
            # *text_32* updates
            
            # if text_32 is starting this frame...
            if text_32.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_32.frameNStart = frameN  # exact frame index
                text_32.tStart = t  # local t and not account for scr refresh
                text_32.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_32, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_32.started')
                # update status
                text_32.status = STARTED
                text_32.setAutoDraw(True)
            
            # if text_32 is active this frame...
            if text_32.status == STARTED:
                # update params
                pass
            
            # if text_32 is stopping this frame...
            if text_32.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_32.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_32.tStop = t  # not accounting for scr refresh
                    text_32.tStopRefresh = tThisFlipGlobal  # on global time
                    text_32.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_32.stopped')
                    # update status
                    text_32.status = FINISHED
                    text_32.setAutoDraw(False)
            
            # *text_33* updates
            
            # if text_33 is starting this frame...
            if text_33.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_33.frameNStart = frameN  # exact frame index
                text_33.tStart = t  # local t and not account for scr refresh
                text_33.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_33, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_33.started')
                # update status
                text_33.status = STARTED
                text_33.setAutoDraw(True)
            
            # if text_33 is active this frame...
            if text_33.status == STARTED:
                # update params
                pass
            
            # if text_33 is stopping this frame...
            if text_33.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_33.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_33.tStop = t  # not accounting for scr refresh
                    text_33.tStopRefresh = tThisFlipGlobal  # on global time
                    text_33.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_33.stopped')
                    # update status
                    text_33.status = FINISHED
                    text_33.setAutoDraw(False)
            
            # *polygon1_4* updates
            
            # if polygon1_4 is starting this frame...
            if polygon1_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon1_4.frameNStart = frameN  # exact frame index
                polygon1_4.tStart = t  # local t and not account for scr refresh
                polygon1_4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon1_4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'polygon1_4.started')
                # update status
                polygon1_4.status = STARTED
                polygon1_4.setAutoDraw(True)
            
            # if polygon1_4 is active this frame...
            if polygon1_4.status == STARTED:
                # update params
                pass
            
            # if polygon1_4 is stopping this frame...
            if polygon1_4.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > polygon1_4.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    polygon1_4.tStop = t  # not accounting for scr refresh
                    polygon1_4.tStopRefresh = tThisFlipGlobal  # on global time
                    polygon1_4.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'polygon1_4.stopped')
                    # update status
                    polygon1_4.status = FINISHED
                    polygon1_4.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                stud_4.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in stud_4.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "stud_4" ---
        for thisComponent in stud_4.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for stud_4
        stud_4.tStop = globalClock.getTime(format='float')
        stud_4.tStopRefresh = tThisFlipGlobal
        thisExp.addData('stud_4.stopped', stud_4.tStop)
        # Run 'End Routine' code from Choose_Sequence_4
        thisExp.addData('studyString1', studyString1)
        thisExp.addData('studyString2', studyString2)
        thisExp.addData('studyString3', studyString3)
        thisExp.addData('studyString4', studyString4)
        
        # optional but often useful
        thisExp.addData('studyString', 
                        studyString1 + studyString2 + studyString3 + studyString4)
        # Run 'End Routine' code from code_10
        trialEnd=globalClock.getTime()
        thisExp.addData("trialEnd", trialEnd)
        trialDur=trialEnd-trialStart
        thisExp.addData("trialDur", trialDur)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if stud_4.maxDurationReached:
            routineTimer.addTime(-stud_4.maxDuration)
        elif stud_4.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-2.000000)
        
        # --- Prepare to start Routine "fixation" ---
        # create an object to store info about Routine fixation
        fixation = data.Routine(
            name='fixation',
            components=[fixa],
        )
        fixation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        fixa.setText('+')
        # store start times for fixation
        fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fixation.tStart = globalClock.getTime(format='float')
        fixation.status = STARTED
        thisExp.addData('fixation.started', fixation.tStart)
        # keep track of which components have finished
        fixationComponents = fixation.components
        for thisComponent in fixation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fixation" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_4, data.TrialHandler2) and thisTrial_loop_4.thisN != trial_loop_4.thisTrial.thisN:
            continueRoutine = False
        fixation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixa* updates
            
            # if fixa is starting this frame...
            if fixa.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixa.frameNStart = frameN  # exact frame index
                fixa.tStart = t  # local t and not account for scr refresh
                fixa.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixa, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixa.started')
                # update status
                fixa.status = STARTED
                fixa.setAutoDraw(True)
            
            # if fixa is active this frame...
            if fixa.status == STARTED:
                # update params
                pass
            
            # if fixa is stopping this frame...
            if fixa.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixa.tStartRefresh + Beat-frameTolerance:
                    # keep track of stop time/frame for later
                    fixa.tStop = t  # not accounting for scr refresh
                    fixa.tStopRefresh = tThisFlipGlobal  # on global time
                    fixa.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixa.stopped')
                    # update status
                    fixa.status = FINISHED
                    fixa.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fixation.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fixation" ---
        for thisComponent in fixation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fixation
        fixation.tStop = globalClock.getTime(format='float')
        fixation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fixation.stopped', fixation.tStop)
        # the Routine "fixation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "tes_4" ---
        # create an object to store info about Routine tes_4
        tes_4 = data.Routine(
            name='tes_4',
            components=[text_36, key_resp_9, polygon2_4],
        )
        tes_4.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from Choose_Test_4
        letter_list = ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]
        testItem = letter_list[test_list4[trial_loop_4.thisN]]
        # Run 'Begin Routine' code from code_15
        if CorrectAnswer == 2:    # target — letter present
            fillColor = "gray"
        else:                     # lure — letter absent
            fillColor = "red"
        # Run 'Begin Routine' code from code_16
        trialStart=globalClock.getTime()
        thisExp.addData("trialStart_test",trialStart)
        text_36.setText(testItem)
        # create starting attributes for key_resp_9
        key_resp_9.keys = []
        key_resp_9.rt = []
        _key_resp_9_allKeys = []
        # store start times for tes_4
        tes_4.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        tes_4.tStart = globalClock.getTime(format='float')
        tes_4.status = STARTED
        thisExp.addData('tes_4.started', tes_4.tStart)
        tes_4.maxDuration = None
        # keep track of which components have finished
        tes_4Components = tes_4.components
        for thisComponent in tes_4.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "tes_4" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_4, data.TrialHandler2) and thisTrial_loop_4.thisN != trial_loop_4.thisTrial.thisN:
            continueRoutine = False
        tes_4.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 3.0:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_36* updates
            
            # if text_36 is starting this frame...
            if text_36.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_36.frameNStart = frameN  # exact frame index
                text_36.tStart = t  # local t and not account for scr refresh
                text_36.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_36, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_36.started')
                # update status
                text_36.status = STARTED
                text_36.setAutoDraw(True)
            
            # if text_36 is active this frame...
            if text_36.status == STARTED:
                # update params
                pass
            
            # if text_36 is stopping this frame...
            if text_36.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_36.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text_36.tStop = t  # not accounting for scr refresh
                    text_36.tStopRefresh = tThisFlipGlobal  # on global time
                    text_36.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_36.stopped')
                    # update status
                    text_36.status = FINISHED
                    text_36.setAutoDraw(False)
            
            # *key_resp_9* updates
            waitOnFlip = False
            
            # if key_resp_9 is starting this frame...
            if key_resp_9.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_9.frameNStart = frameN  # exact frame index
                key_resp_9.tStart = t  # local t and not account for scr refresh
                key_resp_9.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_9, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_9.started')
                # update status
                key_resp_9.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_9.clock.reset)  # t=0 on next screen flip
            
            # if key_resp_9 is stopping this frame...
            if key_resp_9.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > key_resp_9.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    key_resp_9.tStop = t  # not accounting for scr refresh
                    key_resp_9.tStopRefresh = tThisFlipGlobal  # on global time
                    key_resp_9.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_9.stopped')
                    # update status
                    key_resp_9.status = FINISHED
                    key_resp_9.status = FINISHED
            if key_resp_9.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_9.getKeys(keyList=['1','2'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_9_allKeys.extend(theseKeys)
                if len(_key_resp_9_allKeys):
                    key_resp_9.keys = _key_resp_9_allKeys[-1].name  # just the last key pressed
                    key_resp_9.rt = _key_resp_9_allKeys[-1].rt
                    key_resp_9.duration = _key_resp_9_allKeys[-1].duration
                    # was this correct?
                    correct_key = '1' if CorrectAnswer == 2 else '2'
                    if key_resp_9.keys == correct_key:
                        key_resp_9.corr = 1
                    else:
                        key_resp_9.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # *polygon2_4* updates
            
            # if polygon2_4 is starting this frame...
            if polygon2_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                polygon2_4.frameNStart = frameN  # exact frame index
                polygon2_4.tStart = t  # local t and not account for scr refresh
                polygon2_4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(polygon2_4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'polygon2_4.started')
                # update status
                polygon2_4.status = STARTED
                polygon2_4.setAutoDraw(True)
            
            # if polygon2_4 is active this frame...
            if polygon2_4.status == STARTED:
                # update params
                polygon2_4.setFillColor(fillColor, log=False)
                polygon2_4.setLineColor('', log=False)
            
            # if polygon2_4 is stopping this frame...
            if polygon2_4.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > polygon2_4.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    polygon2_4.tStop = t  # not accounting for scr refresh
                    polygon2_4.tStopRefresh = tThisFlipGlobal  # on global time
                    polygon2_4.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'polygon2_4.stopped')
                    # update status
                    polygon2_4.status = FINISHED
                    polygon2_4.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                tes_4.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in tes_4.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "tes_4" ---
        for thisComponent in tes_4.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for tes_4
        tes_4.tStop = globalClock.getTime(format='float')
        tes_4.tStopRefresh = tThisFlipGlobal
        thisExp.addData('tes_4.stopped', tes_4.tStop)
        # Run 'End Routine' code from Choose_Test_4
        thisExp.addData('testItem', testItem)
        # Run 'End Routine' code from code_16
        trialEnd=globalClock.getTime()
        thisExp.addData("trialEnd_test", trialEnd)
        trialDur=trialEnd-trialStart
        thisExp.addData("trialDur_test", trialDur)
        # check responses
        if key_resp_9.keys in ['', [], None]:  # No response was made
            key_resp_9.keys = None
            # was no response the correct answer?!
            if str(CorrectAnswer).lower() == 'none':
               key_resp_9.corr = 1;  # correct non-response
            else:
               key_resp_9.corr = 0;  # failed to respond (incorrectly)
        # store data for trial_loop_4 (TrialHandler)
        trial_loop_4.addData('key_resp_9.keys',key_resp_9.keys)
        trial_loop_4.addData('key_resp_9.corr', key_resp_9.corr)
        if key_resp_9.keys != None:  # we had a response
            trial_loop_4.addData('key_resp_9.rt', key_resp_9.rt)
            trial_loop_4.addData('key_resp_9.duration', key_resp_9.duration)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if tes_4.maxDurationReached:
            routineTimer.addTime(-tes_4.maxDuration)
        elif tes_4.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-3.000000)
        
        # --- Prepare to start Routine "black" ---
        # create an object to store info about Routine black
        black = data.Routine(
            name='black',
            components=[text_20],
        )
        black.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for black
        black.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        black.tStart = globalClock.getTime(format='float')
        black.status = STARTED
        thisExp.addData('black.started', black.tStart)
        black.maxDuration = None
        # keep track of which components have finished
        blackComponents = black.components
        for thisComponent in black.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "black" ---
        # if trial has changed, end Routine now
        if isinstance(trial_loop_4, data.TrialHandler2) and thisTrial_loop_4.thisN != trial_loop_4.thisTrial.thisN:
            continueRoutine = False
        black.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.8:
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_20* updates
            
            # if text_20 is starting this frame...
            if text_20.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_20.frameNStart = frameN  # exact frame index
                text_20.tStart = t  # local t and not account for scr refresh
                text_20.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_20, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_20.started')
                # update status
                text_20.status = STARTED
                text_20.setAutoDraw(True)
            
            # if text_20 is active this frame...
            if text_20.status == STARTED:
                # update params
                pass
            
            # if text_20 is stopping this frame...
            if text_20.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_20.tStartRefresh + .8-frameTolerance:
                    # keep track of stop time/frame for later
                    text_20.tStop = t  # not accounting for scr refresh
                    text_20.tStopRefresh = tThisFlipGlobal  # on global time
                    text_20.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_20.stopped')
                    # update status
                    text_20.status = FINISHED
                    text_20.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer], 
                    playbackComponents=[]
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                black.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in black.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "black" ---
        for thisComponent in black.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for black
        black.tStop = globalClock.getTime(format='float')
        black.tStopRefresh = tThisFlipGlobal
        thisExp.addData('black.stopped', black.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if black.maxDurationReached:
            routineTimer.addTime(-black.maxDuration)
        elif black.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.800000)
        thisExp.nextEntry()
        
    # completed 144.0 repeats of 'trial_loop_4'
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    # get names of stimulus parameters
    if trial_loop_4.trialList in ([], [None], None):
        params = []
    else:
        params = trial_loop_4.trialList[0].keys()
    # save data for this loop
    trial_loop_4.saveAsExcel(filename + '.xlsx', sheetName='trial_loop_4',
        stimOut=params,
        dataOut=['n','all_mean','all_std', 'all_raw'])
    trial_loop_4.saveAsText(filename + 'trial_loop_4.csv', delim=',',
        stimOut=params,
        dataOut=['n','all_mean','all_std', 'all_raw'])
    
    # --- Prepare to start Routine "break_now" ---
    # create an object to store info about Routine break_now
    break_now = data.Routine(
        name='break_now',
        components=[text_7, text_8, text_9, text_10, text_11, text_12, text_13, text_14, text_15, text_16],
    )
    break_now.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for break_now
    break_now.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    break_now.tStart = globalClock.getTime(format='float')
    break_now.status = STARTED
    thisExp.addData('break_now.started', break_now.tStart)
    break_now.maxDuration = None
    # keep track of which components have finished
    break_nowComponents = break_now.components
    for thisComponent in break_now.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "break_now" ---
    break_now.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 10.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_7* updates
        
        # if text_7 is starting this frame...
        if text_7.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_7.frameNStart = frameN  # exact frame index
            text_7.tStart = t  # local t and not account for scr refresh
            text_7.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_7, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_7.started')
            # update status
            text_7.status = STARTED
            text_7.setAutoDraw(True)
        
        # if text_7 is active this frame...
        if text_7.status == STARTED:
            # update params
            pass
        
        # if text_7 is stopping this frame...
        if text_7.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_7.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_7.tStop = t  # not accounting for scr refresh
                text_7.tStopRefresh = tThisFlipGlobal  # on global time
                text_7.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_7.stopped')
                # update status
                text_7.status = FINISHED
                text_7.setAutoDraw(False)
        
        # *text_8* updates
        
        # if text_8 is starting this frame...
        if text_8.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
            # keep track of start time/frame for later
            text_8.frameNStart = frameN  # exact frame index
            text_8.tStart = t  # local t and not account for scr refresh
            text_8.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_8, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_8.started')
            # update status
            text_8.status = STARTED
            text_8.setAutoDraw(True)
        
        # if text_8 is active this frame...
        if text_8.status == STARTED:
            # update params
            pass
        
        # if text_8 is stopping this frame...
        if text_8.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_8.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_8.tStop = t  # not accounting for scr refresh
                text_8.tStopRefresh = tThisFlipGlobal  # on global time
                text_8.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_8.stopped')
                # update status
                text_8.status = FINISHED
                text_8.setAutoDraw(False)
        
        # *text_9* updates
        
        # if text_9 is starting this frame...
        if text_9.status == NOT_STARTED and tThisFlip >= 2-frameTolerance:
            # keep track of start time/frame for later
            text_9.frameNStart = frameN  # exact frame index
            text_9.tStart = t  # local t and not account for scr refresh
            text_9.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_9, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_9.started')
            # update status
            text_9.status = STARTED
            text_9.setAutoDraw(True)
        
        # if text_9 is active this frame...
        if text_9.status == STARTED:
            # update params
            pass
        
        # if text_9 is stopping this frame...
        if text_9.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_9.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_9.tStop = t  # not accounting for scr refresh
                text_9.tStopRefresh = tThisFlipGlobal  # on global time
                text_9.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_9.stopped')
                # update status
                text_9.status = FINISHED
                text_9.setAutoDraw(False)
        
        # *text_10* updates
        
        # if text_10 is starting this frame...
        if text_10.status == NOT_STARTED and tThisFlip >= 3-frameTolerance:
            # keep track of start time/frame for later
            text_10.frameNStart = frameN  # exact frame index
            text_10.tStart = t  # local t and not account for scr refresh
            text_10.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_10, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_10.started')
            # update status
            text_10.status = STARTED
            text_10.setAutoDraw(True)
        
        # if text_10 is active this frame...
        if text_10.status == STARTED:
            # update params
            pass
        
        # if text_10 is stopping this frame...
        if text_10.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_10.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_10.tStop = t  # not accounting for scr refresh
                text_10.tStopRefresh = tThisFlipGlobal  # on global time
                text_10.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_10.stopped')
                # update status
                text_10.status = FINISHED
                text_10.setAutoDraw(False)
        
        # *text_11* updates
        
        # if text_11 is starting this frame...
        if text_11.status == NOT_STARTED and tThisFlip >= 4-frameTolerance:
            # keep track of start time/frame for later
            text_11.frameNStart = frameN  # exact frame index
            text_11.tStart = t  # local t and not account for scr refresh
            text_11.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_11, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_11.started')
            # update status
            text_11.status = STARTED
            text_11.setAutoDraw(True)
        
        # if text_11 is active this frame...
        if text_11.status == STARTED:
            # update params
            pass
        
        # if text_11 is stopping this frame...
        if text_11.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_11.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_11.tStop = t  # not accounting for scr refresh
                text_11.tStopRefresh = tThisFlipGlobal  # on global time
                text_11.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_11.stopped')
                # update status
                text_11.status = FINISHED
                text_11.setAutoDraw(False)
        
        # *text_12* updates
        
        # if text_12 is starting this frame...
        if text_12.status == NOT_STARTED and tThisFlip >= 5-frameTolerance:
            # keep track of start time/frame for later
            text_12.frameNStart = frameN  # exact frame index
            text_12.tStart = t  # local t and not account for scr refresh
            text_12.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_12, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_12.started')
            # update status
            text_12.status = STARTED
            text_12.setAutoDraw(True)
        
        # if text_12 is active this frame...
        if text_12.status == STARTED:
            # update params
            pass
        
        # if text_12 is stopping this frame...
        if text_12.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_12.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_12.tStop = t  # not accounting for scr refresh
                text_12.tStopRefresh = tThisFlipGlobal  # on global time
                text_12.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_12.stopped')
                # update status
                text_12.status = FINISHED
                text_12.setAutoDraw(False)
        # Run 'Each Frame' code from code
        if trial_loop_1.thisTrialN not in [29,59,89,119,149,179,209,239,269]:
            continueRoutine=False
        
        # *text_13* updates
        
        # if text_13 is starting this frame...
        if text_13.status == NOT_STARTED and tThisFlip >= 6-frameTolerance:
            # keep track of start time/frame for later
            text_13.frameNStart = frameN  # exact frame index
            text_13.tStart = t  # local t and not account for scr refresh
            text_13.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_13, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_13.started')
            # update status
            text_13.status = STARTED
            text_13.setAutoDraw(True)
        
        # if text_13 is active this frame...
        if text_13.status == STARTED:
            # update params
            pass
        
        # if text_13 is stopping this frame...
        if text_13.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_13.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_13.tStop = t  # not accounting for scr refresh
                text_13.tStopRefresh = tThisFlipGlobal  # on global time
                text_13.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_13.stopped')
                # update status
                text_13.status = FINISHED
                text_13.setAutoDraw(False)
        
        # *text_14* updates
        
        # if text_14 is starting this frame...
        if text_14.status == NOT_STARTED and tThisFlip >= 7-frameTolerance:
            # keep track of start time/frame for later
            text_14.frameNStart = frameN  # exact frame index
            text_14.tStart = t  # local t and not account for scr refresh
            text_14.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_14, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_14.started')
            # update status
            text_14.status = STARTED
            text_14.setAutoDraw(True)
        
        # if text_14 is active this frame...
        if text_14.status == STARTED:
            # update params
            pass
        
        # if text_14 is stopping this frame...
        if text_14.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_14.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_14.tStop = t  # not accounting for scr refresh
                text_14.tStopRefresh = tThisFlipGlobal  # on global time
                text_14.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_14.stopped')
                # update status
                text_14.status = FINISHED
                text_14.setAutoDraw(False)
        
        # *text_15* updates
        
        # if text_15 is starting this frame...
        if text_15.status == NOT_STARTED and tThisFlip >= 8-frameTolerance:
            # keep track of start time/frame for later
            text_15.frameNStart = frameN  # exact frame index
            text_15.tStart = t  # local t and not account for scr refresh
            text_15.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_15, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_15.started')
            # update status
            text_15.status = STARTED
            text_15.setAutoDraw(True)
        
        # if text_15 is active this frame...
        if text_15.status == STARTED:
            # update params
            pass
        
        # if text_15 is stopping this frame...
        if text_15.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_15.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_15.tStop = t  # not accounting for scr refresh
                text_15.tStopRefresh = tThisFlipGlobal  # on global time
                text_15.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_15.stopped')
                # update status
                text_15.status = FINISHED
                text_15.setAutoDraw(False)
        
        # *text_16* updates
        
        # if text_16 is starting this frame...
        if text_16.status == NOT_STARTED and tThisFlip >= 9-frameTolerance:
            # keep track of start time/frame for later
            text_16.frameNStart = frameN  # exact frame index
            text_16.tStart = t  # local t and not account for scr refresh
            text_16.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_16, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_16.started')
            # update status
            text_16.status = STARTED
            text_16.setAutoDraw(True)
        
        # if text_16 is active this frame...
        if text_16.status == STARTED:
            # update params
            pass
        
        # if text_16 is stopping this frame...
        if text_16.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_16.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_16.tStop = t  # not accounting for scr refresh
                text_16.tStopRefresh = tThisFlipGlobal  # on global time
                text_16.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_16.stopped')
                # update status
                text_16.status = FINISHED
                text_16.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break_now.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in break_now.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "break_now" ---
    for thisComponent in break_now.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for break_now
    break_now.tStop = globalClock.getTime(format='float')
    break_now.tStopRefresh = tThisFlipGlobal
    thisExp.addData('break_now.stopped', break_now.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if break_now.maxDurationReached:
        routineTimer.addTime(-break_now.maxDuration)
    elif break_now.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-10.000000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "end_screen" ---
    # create an object to store info about Routine end_screen
    end_screen = data.Routine(
        name='end_screen',
        components=[text_19, key_resp_5],
    )
    end_screen.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for key_resp_5
    key_resp_5.keys = []
    key_resp_5.rt = []
    _key_resp_5_allKeys = []
    # store start times for end_screen
    end_screen.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    end_screen.tStart = globalClock.getTime(format='float')
    end_screen.status = STARTED
    thisExp.addData('end_screen.started', end_screen.tStart)
    end_screen.maxDuration = None
    # keep track of which components have finished
    end_screenComponents = end_screen.components
    for thisComponent in end_screen.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "end_screen" ---
    end_screen.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_19* updates
        
        # if text_19 is starting this frame...
        if text_19.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_19.frameNStart = frameN  # exact frame index
            text_19.tStart = t  # local t and not account for scr refresh
            text_19.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_19, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_19.started')
            # update status
            text_19.status = STARTED
            text_19.setAutoDraw(True)
        
        # if text_19 is active this frame...
        if text_19.status == STARTED:
            # update params
            pass
        
        # if text_19 is stopping this frame...
        if text_19.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_19.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text_19.tStop = t  # not accounting for scr refresh
                text_19.tStopRefresh = tThisFlipGlobal  # on global time
                text_19.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_19.stopped')
                # update status
                text_19.status = FINISHED
                text_19.setAutoDraw(False)
        
        # *key_resp_5* updates
        waitOnFlip = False
        
        # if key_resp_5 is starting this frame...
        if key_resp_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_5.frameNStart = frameN  # exact frame index
            key_resp_5.tStart = t  # local t and not account for scr refresh
            key_resp_5.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_5, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp_5.started')
            # update status
            key_resp_5.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_5.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_5.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_5.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_5.getKeys(keyList=['1'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_5_allKeys.extend(theseKeys)
            if len(_key_resp_5_allKeys):
                key_resp_5.keys = _key_resp_5_allKeys[-1].name  # just the last key pressed
                key_resp_5.rt = _key_resp_5_allKeys[-1].rt
                key_resp_5.duration = _key_resp_5_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            end_screen.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in end_screen.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "end_screen" ---
    for thisComponent in end_screen.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for end_screen
    end_screen.tStop = globalClock.getTime(format='float')
    end_screen.tStopRefresh = tThisFlipGlobal
    thisExp.addData('end_screen.stopped', end_screen.tStop)
    # check responses
    if key_resp_5.keys in ['', [], None]:  # No response was made
        key_resp_5.keys = None
    thisExp.addData('key_resp_5.keys',key_resp_5.keys)
    if key_resp_5.keys != None:  # we had a response
        thisExp.addData('key_resp_5.rt', key_resp_5.rt)
        thisExp.addData('key_resp_5.duration', key_resp_5.duration)
    thisExp.nextEntry()
    # the Routine "end_screen" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "end_trial" ---
    # create an object to store info about Routine end_trial
    end_trial = data.Routine(
        name='end_trial',
        components=[end2],
    )
    end_trial.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for end_trial
    end_trial.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    end_trial.tStart = globalClock.getTime(format='float')
    end_trial.status = STARTED
    thisExp.addData('end_trial.started', end_trial.tStart)
    end_trial.maxDuration = None
    # keep track of which components have finished
    end_trialComponents = end_trial.components
    for thisComponent in end_trial.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "end_trial" ---
    end_trial.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 10.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *end2* updates
        
        # if end2 is starting this frame...
        if end2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            end2.frameNStart = frameN  # exact frame index
            end2.tStart = t  # local t and not account for scr refresh
            end2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(end2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'end2.started')
            # update status
            end2.status = STARTED
            end2.setAutoDraw(True)
        
        # if end2 is active this frame...
        if end2.status == STARTED:
            # update params
            pass
        
        # if end2 is stopping this frame...
        if end2.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > end2.tStartRefresh + 10-frameTolerance:
                # keep track of stop time/frame for later
                end2.tStop = t  # not accounting for scr refresh
                end2.tStopRefresh = tThisFlipGlobal  # on global time
                end2.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'end2.stopped')
                # update status
                end2.status = FINISHED
                end2.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            end_trial.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in end_trial.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "end_trial" ---
    for thisComponent in end_trial.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for end_trial
    end_trial.tStop = globalClock.getTime(format='float')
    end_trial.tStopRefresh = tThisFlipGlobal
    thisExp.addData('end_trial.stopped', end_trial.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if end_trial.maxDurationReached:
        routineTimer.addTime(-end_trial.maxDuration)
    elif end_trial.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-10.000000)
    thisExp.nextEntry()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
