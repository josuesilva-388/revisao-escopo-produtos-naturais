# Produtos naturais como matéria-prima para materiais eletro-ópticos e absorvedores — revisão de escopo

Repositório de dados e código da revisão de escopo que mapeia a contribuição de
produtos naturais (carotenoides, antocianinas, curcuminoides, quinonas,
chalconas, porfirinas e produtos naturais marinhos) como matéria-prima para
materiais eletro-ópticos e absorvedores/limitadores ópticos, com foco nas
janelas de telecomunicações (1310 e 1550 nm).

## Resumo do pipeline

Busca assistida por IA na API do CrossRef em cinco blocos temáticos
(19 consultas), deduplicação por DOI, triagem por regras explícitas com motivo
de exclusão registrado, verificação de metadados registro a registro e
quantificação da matriz de lacunas pelo Índice de Cobertura de Evidência (ICE).
Busca adicional no OpenAlex incorporou 12 registros pertinentes confirmados por
leitura de resumo. Corpus final: 164 registros únicos verificados,
119 elegíveis.

## Estrutura

    src/agents/      busca.py, triagem.py, verificacao.py (os três agentes),
                     triagem_3x.py (P5), busca_openalex.py (P6),
                     busca_dirigida*.py, pre_dedup.py, diff_corpus.py
    src/metrics/     ice.py (ICE por classe e por etapa),
                     amostra_validacao.py (amostra semente 42),
                     kappa_ic95.py (kappa, sensibilidade, especificidade, IC95%)
    src/figures/     figura1_prisma.py, figura2_distribuicoes.py
    data/raw/        respostas brutas da API
    data/processed/  corpus_164_decisoes.csv, amostra_avaliadores.csv,
                     amostra_gabarito_ia.csv
    data/results/    openalex_novos_131.csv, referencias_fora_corpus.csv,
                     auditoria_corpus.txt
    prompts/         prompts_e_parametros.md
    notebooks/       (vazio nesta versão)

## Como reproduzir

    python src/agents/busca.py            # busca CrossRef (gera corpus)
    python src/agents/triagem.py          # decisão + motivo por registro
    python src/agents/verificacao.py      # resolve os 152 DOIs
    python src/agents/triagem_3x.py       # concordância das 3 execuções
    python src/agents/busca_openalex.py   # busca adicional (P6)
    python src/metrics/amostra_validacao.py  # amostra p/ avaliadores
    python src/metrics/kappa_ic95.py      # após preencher a planilha

## Autores

Josué Caleb Mendes da Silva de Assumpção (UFPA) · Delvek da Silva
Venceslau de Sousa (UFPA) · Maylson de Sousa Serrão (UFPA) · Carlos
Lucas Vieira Barbosa (UFPA) · Carlos Renato Lisboa Francês (UFPA) ·
Allan Douglas Bento da Costa (UFRA) · Davi do Socorro Barros Brasil
(UFPA)

## Como citar

Ver `CITATION.cff` — o GitHub exibe "Cite this repository" com os sete
autores; versão arquivada com DOI 10.5281/zenodo.25203837.

## Licença / contato

Scripts em Python 3.11 (stdlib + pandas/numpy/matplotlib). Sem credenciais nem
chaves de API versionadas. Dúvidas: autores do artigo.
