
🏨 README - Sistema de Reservas Hotel Boa Vista
Este é um sistema de console simples desenvolvido em Python para calcular o valor total de uma reserva de hospedagem no "Hotel Boa Vista". Ele permite que o usuário insira os detalhes da reserva (tipo de apartamento, número de pessoas e dias de estadia) e fornece um relatório com o cálculo final.

📋 Funcionalidades
Entrada de Dados: Solicita o nome do cliente, o tipo de apartamento, a quantidade de pessoas e o número de dias de estadia.

Validação de Entrada: Garante que o tipo de apartamento (1 ou 2), a quantidade de pessoas (máx. 6) e a quantidade de dias (máx. 7) sejam válidos e inseridos corretamente.

Cálculo do Total: Calcula o custo total da estadia com base em uma tabela de diárias predefinida.

Relatório de Reserva: Exibe um resumo formatado da reserva, incluindo o cliente, os detalhes da hospedagem, a diária por pessoa e o valor total.

Loop de Simulação: Permite realizar múltiplas simulações de reserva sem reiniciar o programa.

Estilização: Utiliza a biblioteca colorama para adicionar cores e estilos ao output no terminal.

📐 Estrutura de Diárias
O custo da diária é determinado pelo Tipo de Apartamento e pelo Número de Pessoas, conforme a tabela abaixo:

Tipo de Apartamento	1 Pessoa (R$)	2 Pessoas (R$)	3 Pessoas (R$)	4 Pessoas (R$)	5 Pessoas (R$)	6 Pessoas (R$)
1	20,00	28,00	35,00	42,00	48,00	53,00
2	25,00	34,00	42,00	50,00	57,00	63,00
O cálculo final é dado pela fórmula:

Total=Quantidade de Dias×Di 
a
ˊ
 ria por Pessoa×Quantidade de Pessoas
💻 Como Executar
Pré-requisitos
É necessário ter o Python instalado em seu sistema (versão 3.x recomendada).

Instalação da Dependência
Este projeto utiliza a biblioteca colorama para formatação do texto no terminal. Instale-a usando pip:

Bash
pip install colorama
Execução do Código
Salve o código como hotel.py.

Abra o terminal ou prompt de comando no diretório onde o arquivo foi salvo.

Execute o script com o Python:

Bash
python hotel.py
O sistema exibirá a tela de boas-vindas e solicitará as informações para iniciar a primeira reserva.

⚙️ Detalhes Técnicos
Linguagem: Python

Dependência: colorama

Variável de Diárias: O dicionário DIARIAS armazena a estrutura de preços.

A chave externa (1 ou 2) representa o Tipo de Apartamento.

A chave interna (1 a 6) representa a Quantidade de Pessoas.

Funções:

exibir_titulo(): Exibe o banner de boas-vindas.

realizar_reserva(): Contém toda a lógica de entrada de dados, validação, cálculo e geração do relatório.

Fluxo Principal: Um loop while True chama a função realizar_reserva() e pergunta se o usuário deseja realizar uma nova simulação, encerrando se a resposta não for 's'.
