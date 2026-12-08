import imageio.v3 as iio
try:
    imagens= input("Digite o nome das imagens separadas por vírgula: ")
    nome= input("Digite o nome do arquivo gif: ")
    imagens= imagens.split(", ")
    gif=imagens
    final = []
    for i in gif:
        final.append(iio.imread(i))
except Exception as e:
    print(f"Ocorreu um erro: {e}")
iio.imwrite(f'{nome}.gif', final, duration = 500, loop = 0)