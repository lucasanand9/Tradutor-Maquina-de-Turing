fileINPUT = 'maquinaDeTuring.in'
fileOUTPUT = 'saida.out'
#  <current state> <current symbol> <new symbol> <direction> <new state>
with open(fileINPUT, "r") as f_in:
    with open(fileOUTPUT, "w") as f_out:
        linha = f_in.readline();
        print(linha)
        if ";S" in linha :
            # Traducao: Sipser -> Duplamente infinita
            print("Spiser")
            # coloca uma '#' no inicio da fita
            f_out.write ('0 0 # r qa0\n')
            f_out.write ('0 1 # r qa1\n')
            f_out.write ('\n')
            # Faz o right-shift
            f_out.write ('qa0 1 0 r qa1\n')
            f_out.write ('qa0 0 0 r qa0\n')
            f_out.write ('qa0 _ 0 r fim\n')
            f_out.write ('\n')
            f_out.write ('qa1 0 1 r qa0\n')
            f_out.write ('qa1 1 1 r qa1\n')
            f_out.write ('qa1 _ 1 r fim\n')
            f_out.write ('\n')
            # coloca um '@' no final da fita
            f_out.write ('fim _ @ l ini\n')
            # volta para o comeco da fita e depois leva para o estado inicial da maquina original
            f_out.write ('ini 1 1 l ini\n')
            f_out.write ('ini 0 0 l ini\n')
            f_out.write ('ini _ _ l ini\n')
            f_out.write ('ini # # r 0S\n')
            f_out.write ('\n')

            # Comeca a copiar a maquina original para a traduzida
            estadosVisitados = []
            for line in f_in.readlines() :
                estado = line.split(" ")
                while "" in estado:
                    estado.remove("")
                if ';' in estado[0] or "\n" in estado[0] :
                    continue
                if estado[0] not in estadosVisitados :
                    estadosVisitados.append(estado[0]) 

                    # Correcao
                    f_out.write(f"{estado[0]}S # # R ltc_{estado[0]}\n") # ltc = Left Tape Correction
                    f_out.write(f"{estado[0]}S @ _ R rtc_{estado[0]}\n") # rtc = Right Tape Correction

                    # correcao do rtc(mais facil)
                    f_out.write(f"rtc_{estado[0]} _ @ L {estado[0]}S\n")

                    # correcao do ltc (mais complexo)
                    f_out.write(f"ltc_{estado[0]} 0 _ r sr0_{estado[0]}\n")
                    f_out.write(f"ltc_{estado[0]} 1 _ r sr1_{estado[0]}\n")
                    f_out.write(f"ltc_{estado[0]} _ _ r sr__{estado[0]}\n")
                    f_out.write(f"ltc_{estado[0]} @ _ r sr@_{estado[0]}\n")

                    f_out.write(f"sr0_{estado[0]} 0 0 r sr0_{estado[0]}\n")
                    f_out.write(f"sr0_{estado[0]} 1 0 r sr1_{estado[0]}\n")
                    f_out.write(f"sr0_{estado[0]} _ 0 r sr__{estado[0]}\n")
                    f_out.write(f"sr0_{estado[0]} @ 0 r sr@_{estado[0]}\n")

                    f_out.write(f"sr1_{estado[0]} 0 1 r sr0_{estado[0]}\n")
                    f_out.write(f"sr1_{estado[0]} 1 1 r sr1_{estado[0]}\n")
                    f_out.write(f"sr1_{estado[0]} _ 1 r sr__{estado[0]}\n")
                    f_out.write(f"sr1_{estado[0]} @ 1 r sr@_{estado[0]}\n")

                    f_out.write(f"sr__{estado[0]} 0 _ r sr0_{estado[0]}\n")
                    f_out.write(f"sr__{estado[0]} 1 _ r sr1_{estado[0]}\n")
                    f_out.write(f"sr__{estado[0]} _ _ r sr__{estado[0]}\n")
                    f_out.write(f"sr__{estado[0]} @ _ r sr@_{estado[0]}\n")

                    f_out.write(f"sr@_{estado[0]} _ @ l ini_{estado[0]}\n")

                    f_out.write(f"ini_{estado[0]} 0 0 l ini_{estado[0]}\n")
                    f_out.write(f"ini_{estado[0]} 1 1 l ini_{estado[0]}\n")
                    f_out.write(f"ini_{estado[0]} _ _ l ini_{estado[0]}\n")
                    f_out.write(f"ini_{estado[0]} # # r {estado[0]}S\n")

                estado[0] = f"{estado[0]}S"
                if ("halt" not in estado[4]) and ("halt-accept" not in estado[4]):
                    estado[4] = estado[4].replace("\n", "")
                    estado[4] = f"{estado[4]}S"
                f_out.write(f"{estado[0]} {estado[1]} {estado[2]} {estado[3]} {estado[4]}\n")

        elif ";I" in linha:
            # Traducao Duplamente infinita -> Sipser
            print("Duplamente Infinita")
            # coloca uma '#' no inicio da fita
            f_out.write ('0 0 # r qa0\n')
            f_out.write ('0 1 # r qa1\n')
            f_out.write ('\n')
            # Faz o right-shift
            f_out.write ('qa0 1 0 r qa1\n')
            f_out.write ('qa0 0 0 r qa0\n')
            f_out.write ('qa0 _ 0 r ini\n')
            f_out.write ('\n')
            f_out.write ('qa1 0 1 r qa0\n')
            f_out.write ('qa1 1 1 r qa1\n')
            f_out.write ('qa1 _ 1 r ini\n')
            f_out.write ('\n')
            # volta para o comeco da fita e depois leva para o estado inicial da maquina original
            f_out.write ('ini 1 1 l ini\n')
            f_out.write ('ini 0 0 l ini\n')
            f_out.write ('ini _ _ l ini\n')
            f_out.write ('ini # # r 0I\n')
            f_out.write ('\n')

            # Comeca a copiar a maquina original para a traduzida
            estadosVisitados = []
            for line in f_in.readlines() :
                estado = line.split(" ")

                while "" in estado:
                    estado.remove("")

                if ';' in estado[0] or "\n" in estado[0] :
                    continue
                if estado[0] not in estadosVisitados :
                    estadosVisitados.append(estado[0]) 
                    # mola
                    f_out.write(f"{estado[0]}I # # R {estado[0]}I\n")
                
                estado[0] = f"{estado[0]}I"
                if ("halt" not in estado[4]) and ("halt-accept" not in estado[4]):
                    estado[4] = estado[4].replace("\n", "")
                    estado[4] = f"{estado[4]}I"
                f_out.write(f"{estado[0]} {estado[1]} {estado[2]} {estado[3]} {estado[4]}\n")
                


        else:
            # Erro na formatacao do arquivo
            print("Arquivo esta formatado da forma errada")