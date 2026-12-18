# juridico-br

Plugins jurídicos brasileiros para o Claude Code, feitos a partir de dois servidores MCP de código aberto (licença MIT):

- [lexmcp](https://github.com/ehrodan/lexmcp), de Nikolas de Hor, separado em plugins por área;
- [brlaw_mcp_server](https://github.com/pdmtt/brlaw_mcp_server), de Pedro Roque de Mattia.

## Instalar

```
/plugin marketplace add nelsoonazevedo-dev/juridico-br
```

```
/plugin install lex-processos@juridico-br
/plugin install lex-prazos-dje@juridico-br
/plugin install lex-legislacao@juridico-br
/plugin install lex-escrita@juridico-br
/plugin install lex-raciocinio-escrita@juridico-br
/plugin install brlaw-precedentes@juridico-br
```

Os servidores precisam do [uv](https://docs.astral.sh/uv/) instalado. O `brlaw-precedentes` baixa um Chromium na primeira vez que roda, o que pode levar alguns minutos.

## Plugins

| Plugin | O que faz | Origem |
|---|---|---|
| lex-processos | Processos de 91 tribunais pelo DataJud do CNJ: dados, movimentações, resumo e monitoramento em lote | lexmcp |
| lex-prazos-dje | Prazos do CPC em dias úteis e intimações do Domicílio Judicial Eletrônico (a confirmação de leitura fica em modo de teste por padrão) | lexmcp |
| lex-legislacao | LexML e base local de leis com texto oficial por artigo, incluindo as NRs do MTE | lexmcp |
| lex-escrita | Minutas, argumentos, auditoria de citações, Visual Law e Word | lexmcp |
| lex-raciocinio-escrita | Skill de raciocínio e escrita jurídica | lexmcp |
| brlaw-precedentes | Jurisprudência do STF, STJ e TST pesquisada direto nos sites oficiais | brlaw_mcp_server |

Os plugins `lex-*` rodam o servidor do lexmcp mostrando só as ferramentas da sua área. A base local de leis fica em `~/.lexmcp`. Cada plugin traz a licença do projeto de origem.
