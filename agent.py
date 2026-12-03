"""Agente Roteirista: usa a skill roteiro-de-video, decide quantos roteiros fazer,
evita repetir ideias (via ferramenta) e salva os arquivos sozinho."""
import os, sys, pathlib, datetime
import anthropic

ROOT = pathlib.Path(__file__).parent
SKILL = (ROOT / "skills/roteiro-de-video/SKILL.md").read_text(encoding="utf-8")
OUT = ROOT / "roteiros"
OUT.mkdir(exist_ok=True)
MODEL = os.getenv("MODEL", "claude-sonnet-5-5")
client = anthropic.Anthropic()  # lê ANTHROPIC_API_KEY do ambiente

TOOLS = [
    {"name": "listar_roteiros_anteriores",
     "description": "Lista os títulos de roteiros já criados, para não repetir ideias.",
     "input_schema": {"type": "object", "properties": {}}},
    {"name": "salvar_roteiro",
     "description": "Salva um roteiro finalizado em arquivo .md.",
     "input_schema": {"type": "object",
                      "properties": {"titulo": {"type": "string"}, "conteudo": {"type": "string"}},
                      "required": ["titulo", "conteudo"]}},
]

def usar_ferramenta(nome, args):
    if nome == "listar_roteiros_anteriores":
        arquivos = sorted(p.stem for p in OUT.glob("*.md"))
        return "\n".join(arquivos) or "Nenhum roteiro anterior."
    if nome == "salvar_roteiro":
        slug = "".join(c if c.isalnum() else "-" for c in args["titulo"].lower())[:50].strip("-")
        arq = OUT / f"{datetime.date.today()}-{slug}.md"
        arq.write_text(args["conteudo"], encoding="utf-8")
        return f"Salvo em {arq.name}"
    return "Ferramenta desconhecida."

def main(nicho, qtd=3):
    system = ("Você é um agente roteirista de vídeos curtos. Siga EXATAMENTE a skill abaixo.\n\n"
              + SKILL)
    pedido = (f"Nicho: {nicho}. Crie {qtd} roteiros novos para esta semana. "
              "Primeiro liste os roteiros anteriores para não repetir. "
              "Depois salve cada roteiro com a ferramenta salvar_roteiro. "
              "Ao final, resuma o que foi criado em 3 linhas.")
    msgs = [{"role": "user", "content": pedido}]
    while True:
        r = client.messages.create(model=MODEL, max_tokens=4000,
                                   system=system, tools=TOOLS, messages=msgs)
        msgs.append({"role": "assistant", "content": r.content})
        if r.stop_reason != "tool_use":
            print("".join(b.text for b in r.content if b.type == "text"))
            return
        resultados = []
        for b in r.content:
            if b.type == "tool_use":
                print(f"🔧 {b.name}")
                resultados.append({"type": "tool_result", "tool_use_id": b.id,
                                   "content": usar_ferramenta(b.name, b.input)})
        msgs.append({"role": "user", "content": resultados})

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "edição de vídeo para iniciantes",
         int(sys.argv[2]) if len(sys.argv) > 2 else 3)
