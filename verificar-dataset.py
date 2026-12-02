import os
import sys

def verificar_paridade_pasta_unica(caminho_pasta):
    """
    Verifica a paridade entre imagens e labels dentro de uma mesma pasta misturada.
    """
    extensoes_img = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')
    
    imagens_dict = {}
    labels_dict = {}

    if os.path.exists(caminho_pasta):
        for f in os.listdir(caminho_pasta):
            caminho_completo = os.path.join(caminho_pasta, f)
            if os.path.isfile(caminho_completo):
                nome_base, ext = os.path.splitext(f)
                ext_lower = ext.lower()
                
                if ext_lower in extensoes_img:
                    imagens_dict[nome_base] = f
                elif ext_lower == '.txt':
                    # Ignora arquivos como 'classes.txt'
                    if f.lower() != 'classes.txt':
                        labels_dict[nome_base] = f

    set_imgs = set(imagens_dict.keys())
    set_lbls = set(labels_dict.keys())

    imgs_sem_label = [imagens_dict[nome] for nome in (set_imgs - set_lbls)]
    labels_sem_img = [labels_dict[nome] for nome in (set_lbls - set_imgs)]

    return {
        'total_imagens': len(set_imgs),
        'total_labels': len(set_lbls),
        'imgs_sem_label': sorted(imgs_sem_label),
        'labels_sem_img': sorted(labels_sem_img)
    }

def executar_verificacao(pastas_splits, arquivo_saida_txt):
    # --- PASSO DE VERIFICAÇÃO DE EXISTÊNCIA DAS PASTAS ---
    print("=== TESTANDO EXISTÊNCIA DAS PASTAS ===")
    todas_existem = True
    for nome_split, caminho in pastas_splits.items():
        caminho_abs = os.path.abspath(caminho)
        if os.path.exists(caminho):
            print(f"[OK] Pasta '{nome_split}' encontrada: {caminho_abs}")
        else:
            print(f"[ERRO] Pasta '{nome_split}' NÃO encontrada no caminho: {caminho_abs}")
            todas_existem = False

    if not todas_existem:
        print("\n[ABORTADO] Verifique a variável PASTA_RAIZ ou os caminhos dos diretórios e tente novamente.")
        sys.exit(1)

    print("\n" + "="*50 + "\n")

    # --- INÍCIO DA LEITURA E VERIFICAÇÃO DOS ARQUIVOS ---
    relatorio_linhas = []
    relatorio_linhas.append("=== RELATÓRIO DE VERIFICAÇÃO DE DATASET (PASTAS MISTURADAS) ===\n")

    for nome_split, caminho_pasta in pastas_splits.items():
        res = verificar_paridade_pasta_unica(caminho_pasta)

        header = f"--- SPLIT: {nome_split.upper()} ---"
        print(header)
        relatorio_linhas.append(header)
        
        info_total = (
            f"Caminho da pasta:  {os.path.abspath(caminho_pasta)}\n"
            f"Total de Imagens:  {res['total_imagens']}\n"
            f"Total de Labels:   {res['total_labels']}\n"
            f"Imagens sem label: {len(res['imgs_sem_label'])}\n"
            f"Labels sem imagem: {len(res['labels_sem_img'])}\n"
        )
        print(info_total)
        relatorio_linhas.append(info_total)

        if res['imgs_sem_label']:
            relatorio_linhas.append("  [!] Imagens sem label:")
            for img in res['imgs_sem_label']:
                relatorio_linhas.append(f"      - {img}")
            relatorio_linhas.append("")
        else:
            relatorio_linhas.append("  [OK] Todas as imagens possuem label.")

        if res['labels_sem_img']:
            relatorio_linhas.append("  [!] Labels sem imagem:")
            for lbl in res['labels_sem_img']:
                relatorio_linhas.append(f"      - {lbl}")
            relatorio_linhas.append("")
        else:
            relatorio_linhas.append("  [OK] Todos os labels possuem imagem.")

        relatorio_linhas.append("\n" + "="*50 + "\n")
        print("-" * 50)

    # Salvando no arquivo .txt
    with open(arquivo_saida_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(relatorio_linhas))

    print(f"\n[SUCESSO] Relatório salvo com sucesso em: {os.path.abspath(arquivo_saida_txt)}")


# ==============================================================================
# CONFIGURAÇÃO DOS CAMINHOS DO SEU DATASET
# ==============================================================================
if __name__ == "__main__":
    # Altere aqui para a pasta principal onde estão as 3 pastas (train, val, test)
    # PASTA_RAIZ = "trab-jairo-parte-2" 

    splits = {
        "train": os.path.join( "train\Treino"),
        "val": os.path.join("val\Validacao"),
        "test": os.path.join("test\Testes")
    }

    ARQUIVO_RELATORIO = "relatorio_verificacao_dataset.txt"

    executar_verificacao(splits, ARQUIVO_RELATORIO)