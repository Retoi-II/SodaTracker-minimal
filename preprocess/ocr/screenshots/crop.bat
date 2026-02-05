@echo off
set "folder=preprocess\ocr\screenshots"

if not exist "%folder%\" (
    mkdir "%folder%"
    echo Folder created: %folder%
) else (
    echo Folder already exists.
)

magick mogrify -path cropped -crop 640x285+420+300 *.jpg
pause
