@echo off

REM Batch file to run speech segmentation

REM Set the default test file name
set TEST_FILE=test_audio.wav

REM Check if an input file was provided
if "%~1"=="" (
    echo Usage: run_segmentation.bat [path_to_input_file]
    echo Example: run_segmentation.bat video.mp4
    echo.
    echo If you don't have an audio file, we can generate a test file.
    echo
    choice /C YN /M "Do you want to generate a test audio file?" 
    
    if errorlevel 2 (
        echo
        echo Please provide an audio or video file as input.
        pause
        exit /b 1
    )
    
    REM Generate test audio file
    echo Generating test audio file...
    python generate_test_audio.py
) else (
    set TEST_FILE=%~1
)

REM Install requirements
echo Installing required Python packages...
pip install -r requirements.txt

REM Run the speech segmentation script
echo Running speech segmentation on %TEST_FILE%...
python speech_segmentation.py %TEST_FILE%

REM Pause to see the output
pause