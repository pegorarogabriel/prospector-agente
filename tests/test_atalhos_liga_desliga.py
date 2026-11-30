"""Contrato entre rodar.bat/desligar.bat e a chave dos workflows agendados.

Os workflows só rodam no agendamento quando vars.PROSPECTOR_ENABLED == 'true'
(comparação exata de texto). Estes testes garantem que os atalhos gravam
exatamente a chave e os valores que os workflows leem, no repositório certo.
"""

import re
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
WORKFLOWS_AGENDADOS = ["collect.yml", "replies.yml", "weekly.yml"]
REPO = "pegorarogabriel/prospector-agente"


def _set_do_atalho(nome: str) -> tuple[str, str, str]:
    texto = (RAIZ / nome).read_text(encoding="utf-8")
    achados = re.findall(r"gh variable set (\S+) --body (\S+) --repo (\S+)", texto)
    assert len(achados) == 1, f"{nome} deveria ter um único 'gh variable set'"
    return achados[0]


@pytest.mark.parametrize("workflow", WORKFLOWS_AGENDADOS)
def test_workflow_agendado_le_a_chave(workflow: str) -> None:
    texto = (RAIZ / ".github" / "workflows" / workflow).read_text(encoding="utf-8")
    assert "vars.PROSPECTOR_ENABLED == 'true'" in texto


@pytest.mark.parametrize(("nome", "valor"), [("rodar.bat", "true"), ("desligar.bat", "false")])
def test_atalho_grava_a_chave_e_o_valor_certos(nome: str, valor: str) -> None:
    chave, body, repo = _set_do_atalho(nome)
    assert chave == "PROSPECTOR_ENABLED"
    assert body == valor  # minúsculo: o workflow compara com 'true' exato
    assert repo == REPO


@pytest.mark.parametrize("nome", ["rodar.bat", "desligar.bat"])
def test_atalho_para_se_o_set_falhar(nome: str) -> None:
    texto = (RAIZ / nome).read_text(encoding="utf-8")
    depois_do_set = texto.split("gh variable set", 1)[1]
    assert re.match(r"[^\n]*\n\s*if errorlevel 1 \(", depois_do_set)
    assert "exit /b 1" in depois_do_set.split("gh variable get", 1)[0]
