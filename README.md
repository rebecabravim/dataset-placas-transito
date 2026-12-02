# Dataset de Placas de Trânsito

Este repositório contém o dataset de placas de trânsito utilizado no projeto de Visão Computacional para treinamento de modelos de detecção yolov9-m e yolov9-s.

O dataset foi obtido a partir do Roboflow no formato YOLO/Darknet. O dataset original foi reorganizado e precisou ser limpo, para retirada de imagens repetidas ou muito parecidas, e imagens artificiais, a fim de se evitar o overfitting no treinamento do modelo. O dataset foi completado com imagens (prints) tiradas do Google Maps.

## Estrutura do dataset

O dataset está dividido em três conjuntos: `train`, `valid` e `test`. Além dessas pastas, o projeto possui a pasta `placas_organizadas`, que possui cópias das imagens e labels dos 3 diretórios anteriores, porém organizadas por classes.

A estrutura geral do projeto é:

```text
projeto/
├── placas-organizadas/
├── test/
├── train/
└── val/

```

* `train`: imagens utilizadas para treinamento do modelo.
* `valid`: imagens utilizadas para validação durante o desenvolvimento.
* `test`: imagens utilizadas para avaliação final do modelo.

A pasta `placas_organizadas` é uma estrutura derivada. Ela é utilizada para organizar as imagens de acordo com as classes encontradas nas anotações.

## Labels
Os arquivos labels possuem as anotações das imagens no formato YOLO, identificando as classes das placas de trânsito e suas respectivas coordenadas e dimensões nas imagens.

O arquivo guia-labels-utilizadas apresenta a correspondência entre os identificadores numéricos das 14 classes e os nomes das placas de trânsito utilizadas no dataset.
