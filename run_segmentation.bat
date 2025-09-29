@echo off

REM Batch file to run speech segmentation

REM Set the default test file name
set TEST_FILE=test_audio.wav

REM Check if an input file was provided
if not "%1"=="" set TEST_FILE=%1