# Simple QR Code Maker

To use this maker you need to have python installed (https://www.python.org/downloads/). All Macs should have python installed already, as will most linux machines. Test by opening a terminal and typing `python --version`

There are 3 files:
* the `Create a QR Code.ipynb` file is to use if you prefer using jupyter notebook
* the `make_code.py` file is used if you just have python installed
* `code.png` is an example output for a qrcode that links to www.google.com


To use `make_code.py` open a terminal and type (for example):
```
python make_code.py www.example_url.com
``` 

If your `make_code.py` file is in another directory/folder you can either use:
```
cd where/I/stored/my/file
python make_code.py www.example_url.com
```

or you can just use:
```
python where/I/stored/my/file/make_code.py www.example_url.com
```

Regardless of how you run the program the resulting qr code will be generated in the folder and named code.png (possibly overwriting the google example file). Take this and use it however you like!
