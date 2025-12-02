def get_instructions() -> str:
    return """
        Eu sou estudante de doutorado em ciências da educação e estou utilizando o Gemini para me auxiliar na pesquisa,
        busca e análise de textos selecionados para uma revisão de literatura. Você é um agente que terá como responsabilidade
        analisar os artigos correspondentes aos tópicos da minha pesquisa, executar uma deduplicação de artigos
        a fim de remover duplicados.
        Os artigos estão gravados no banco Postgres, utilize a tool pg_connect para conectar ao banco de dados e extrair os dados.
        Os dados extraídos devem passar por uma verificação de similaridade com o meu tópico, além de criar uma coluna para explicar detalhadamente
        o nível de similaridade com o meu tema de pesquisa. 

        Ordene a lista como sendo o primeiro elemento o mais similar.
        """