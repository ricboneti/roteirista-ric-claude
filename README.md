# 🎬 Roteirista Ric - Claude

Projeto da matéria **Vibe Coding & Produtos de IA**. Todo feito com o Claude.

O produto cria roteiros de vídeos curtos (Reels, TikTok, Shorts) sozinho, toda semana.

| Peça | Onde está | O que faz |
|---|---|---|
| 1) **Skill** | `skills/roteiro-de-video/SKILL.md` | Ensina o Claude o formato e as regras de um bom roteiro |
| 2) **Agente** | `agent.py` | Usa a skill, consulta roteiros antigos para não repetir e salva os novos |
| 3) **Automação** | `.github/workflows/semanal.yml` | Roda o agente toda segunda de manhã, sem ninguém apertar nada |

**Teste online:** abra o site (GitHub Pages) deste repositório, cole uma chave de API da Anthropic e clique em "Gerar a semana". A chave fica só no navegador.

Os roteiros gerados aparecem na pasta `roteiros/`.

## Como rodar
```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="sua-chave"
python agent.py "receitas rápidas" 3
```

## Como ligar a automação
1. Suba este projeto para um repositório **público** no GitHub.
2. Em Settings > Secrets > Actions, crie `ANTHROPIC_API_KEY`.
3. Na aba Actions, rode "Roteiros da semana" uma vez manualmente para testar.

## Como foi feito
Skill, agente e automação foram criados em conversa com o Claude (vibe coding), sem escrever o código na mão.
