import os
from json import dumps,loads
from tqdm import tqdm

class Encoder:
    def __init__(self):pass

    def encode_file(self,file_path):
        # Abre o arquivo em bytes
        data = open(file_path,'rb').read()

        file = []

        for c in data:
            # Faz um cálculo fubanga para transformar os bytes em outra coisa
            # Leve obs: O arquivo json fica imenso
            temp = (c*10)*120+200
            file.append(temp)

        return file

    def decode_file(self,encoded_file):
        decoded = []

        for c in encoded_file:
            temp = int((c-200)/1200)
            decoded.append(temp)

        return decoded

    def pack_folder(self,folder_path,make_file=False):
        data = {}
        # Count total number of files first (for tqdm)
        file_count = sum(len(files) for _, _, files in os.walk(folder_path))
        folders = []

        with tqdm(total=file_count,desc="Encriptando",unit="file") as pbar:
            for root, dirs, files in os.walk(folder_path):
                for file in files:
                    full_path = os.path.join(root, file)
                    data[full_path] = self.encode_file(full_path)
                    if os.path.join(root) not in folders:folders.append(os.path.join(root))
                    pbar.set_postfix(file=file)
                    pbar.update(1)
        data["folders"] = folders

        if make_file is not False:open(str(folder_path+'.json').lower(),'w').write(dumps(data))

        return data

    def unpack_folder(self,data):
        data = loads(open(data,'r').read())
        with tqdm(total=len(data["folders"]),desc="Criando Pastas") as pbar:
            for c in data["folders"]:
                print(c)
                try:
                    os.mkdir(c)
                except:pass
                pbar.update(1)
            
        del data["folders"]

        for file, content in tqdm(data.items(), desc="Writing files", unit="file"):
            tqdm.write(f"Writing: {file}")  # optional: shows filename above the bar
            with open(file, 'wb') as f:
                f.write(bytes(self.decode_file(content)))

