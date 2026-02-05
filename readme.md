# Project Name: SodaTracker #Stella-Sora-Pull-History

<p align="center">
  <img src="https://via.placeholder.com/150" alt="Logo" width="100">
  <br>
  <i><b>SodaTracker</b> is a <b>Stella Sora pull history tracker</b> that uses OCR to convert screenshots into a searchable JSON database.</i>
  <br>
  <i>You can say: "Kinda make things difficult application to track your gacha pull history on Stella Sora Game."</i>
  <br>
  <i>at least for now.</i>
</p>

---

## 🚀 Features
* **Feature 1**: Automatic screenshot cropping to make your files ready to ocread.
* **Feature 2**: Convert your cropped image to json string.
* **Feature 3**: *Be Creative Myself*. Go find yourself a method to serve your fresh json pull string.

## 🛠️ Installation (windows)
To get this project running locally, follow these steps:

1. **Clone the repository**:

   ```bash
   git clone [https://github.com/Retoi-II/SodaTracker.git](https://github.com/Retoi-II/SodaTracker.git)


2. **Install Python** *(if you haven't or you don't know how to host the data you captured)*
    <p>For reference, i am using 3.12.0 version, so it's 3.12.0++ version :)</p>


3. **Install Package Manager**

    <p>I'd prefer chocolatey as my package manager, you can use whatever you have and perform the installation with equivalent command.</p>


4. **Install Magick and Tesseract-OCR**

    ```bash
    choco install imagemagick -y
    choco install tesseract-ocr -y


3. **Collect the dependency in requirements.txt and library**

    ```bash
    py -m pip install -r requirements.txt
    py -m pip install pillow
    py -m pip install flask
    py -m pip install pytesseract
    ```
    
    <p><b>Flask</b> is just a lightweight web server, it's just one of the countless framework to serve json data as table or other method, stick with this if you don't know what to do anyway.</p>


4. **How do you actually collect your pulls history**
    <h4>Pay attention to this</h4>
    <ul>
        <li>Make sure you only make batch screenshot on one type of banner, don't mix multiple banner tipe in one batch.</li>
        <li>Start your screenshot from the first page as starting point up to last page as end point, you can choose whatever range you want or even starting point itself.</li>
        <li>To make things easier make sure you have snipping tools <i>(if you are using windows)</i> which will saves your screenshot automatically.</li>
    </ul>
    <h4>The capture step x step</h4>
    <ul>
        <li>Make sure your game on <b>1280x720 windowed</b> instance.</li>
        <li><b>Press Win+Shift+S</b> > choose "Window Mode" > point Stella Sora instance as capture area.</li>
        <li>Do it repeatedly until the point you wish.</li>
        <li><b>Copy</b> all the captured image to .\preprocess\ocr\screenshots</li>
        <li><b>Execute the crop.bat</b></li>
        <li><b>Open</b> the .preprocess\ocr\screenshot\cropped folder and <b>move</b> all the cropped to above directory, <b>replace</b> the uncropped images.</li>
        <li><b>Navigate</b> to .preprocess\ocr directory and <b>run</b> the python file <code>py read_gacha_to_json.py</code></li>
        <li>Check the folder and you will find <b>gacha_history.json</b></li>
    </ul>
    <h4>Footnote</h4>
    <ul>
        <li>It doesn't give you "ItemType" and "Star/Rarity" line yet. You can ask AI to do that, find the prompt on .\preprocess folder.</li>
        <li>Do whatever you want with the collected data, as advise you can just copy and pasting the content to flask template i have shared on the root folder.</li>
        <li>You can customize the content served by edit the index.html on .\template directory</li>

    </ul>


5. **Load your captured json with flask app**
    <p>I said you can use my flask template, but there are countless of possibility. You can use whatever method you know to serve a data yourself. In case you decided to just using my flask template this is the command line.</p>

    ```bash
    py -m flask --app flask_template.py run -p 5000

## Future plan with this repository
I have plan to extend the feature of this project in the future, but i have no time or just lazy for now. If you interested to develop this application, then feel free to contribute yourself.
