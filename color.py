from PIL import Image
from os import mkdir,listdir
from shutil import rmtree
from json import loads,dumps
from random import randint

class Colorenc:
    def __init__(self):
        self.output_folder = "Encoded Message"
        self.frame = (1000,1000)

    def generate_colormap(self,save=True):
        temp = []
        while True:
            t = (randint(0,255),randint(0,255),randint(0,255))
            if t not in temp:
                temp.append(t)
            if len(temp) == 255:
                break
        
        colormap = temp.copy()

        if save:open("colormap.json",'w').write(dumps(colormap))

        return colormap

    def encode(self,colormap:list,message:str,output_folder:str=None):
        if output_folder == None:output_folder = self.output_folder


        message = list(message.encode('utf-8'))
        encoded = []
        for c in message:encoded.append(colormap[c])

        images = []

        for c in encoded:images.append(Image.new("RGB",(50,50),tuple(c)))
        
        try:mkdir(output_folder)
        except:
            rmtree(output_folder)
            mkdir(output_folder)

        cont = 0

        for c in images:
            c.save(f'{output_folder}/{cont}.png')
            cont += 1

    def decode(self,colormap:list,encoded_png_folder:str):
        def organize_folder(folder):
            folder = listdir(encoded_png_folder)
            temp = []
            for c in folder:
                temp.append(int(c.split('.')[0]))

            temp.sort()
            folder = []

            for c in temp:
                folder.append(f'{encoded_png_folder}/{c}.png')

            return folder
        
        encoded_png_folder = organize_folder(encoded_png_folder)

        colors = []

        for c in encoded_png_folder:
            image = Image.open(c)
            image = image.convert("RGB")
            color = image.getpixel((0,0))[:3]
            colors.append(color)

        message = []

        for c in colors:
            c = list(c)
            message.append(colormap.index(c))

        message = bytes(message).decode('utf-8')

        return message


colormap = loads(open("colormap.json",'r').read())

for c in listdir("OneDrive"):
    message = str(open(f"OneDrive/{c}","rb").read())
    print(f"{c} - ENCRIPTANDO ...")
    Colorenc().encode(colormap,message,output_folder=f"{c.split('.')[0]}")
    print(f"{c} - FOI ENCRIPTADO!")
