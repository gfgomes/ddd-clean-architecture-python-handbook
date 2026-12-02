"""Fitness Function de Arquitetura via AST Python (Regra de Dependência + Bounded Contexts).

Este teste analisa estaticamente TODOS os arquivos `.py` em `src/` e FALHA o CI caso:
1. Qualquer arquivo em `*/domain/` importe `application`, `adapters`, `sqlite3`, `fastapi`, `pydantic` ou `sqlalchemy`.
2. Qualquer arquivo em `*/application/` importe `adapters`, `sqlite3`, `fastapi`, `pydantic` ou `sqlalchemy`.
3. O domínio de `checkout` importe diretamente o contexto `payments` (ou vice-versa) pulando a ACL!
"""

from __future__ import annotations

import ast
import pathlib
import unittest

SRC_ROOT = pathlib.Path(__file__).resolve().parents[1] / "src"

FORBIDDEN_IN_DOMAIN = {"application", "adapters", "sqlite3", "fastapi", "pydantic", "sqlalchemy", "web_fastapi"}
FORBIDDEN_IN_APPLICATION = {"adapters", "sqlite3", "fastapi", "pydantic", "sqlalchemy", "web_fastapi"}


def extract_import_tokens(py_file: pathlib.Path) -> set[str]:
    tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
    tokens: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                tokens.update(alias.name.split("."))
        elif isinstance(node, ast.ImportFrom) and node.module:
            tokens.update(node.module.split("."))
    return tokens


class TestCleanArchitectureDependencyRule(unittest.TestCase):
    def test_domain_layers_have_zero_outer_dependencies(self) -> None:
        domain_files = list(SRC_ROOT.rglob("domain/*.py"))
        self.assertGreater(len(domain_files), 0)
        for py_file in domain_files:
            tokens = extract_import_tokens(py_file)
            violations = tokens & FORBIDDEN_IN_DOMAIN
            self.assertFalse(
                violations,
                msg=f"Violação da Regra de Dependência em {py_file.relative_to(SRC_ROOT)}: {violations}",
            )

    def test_application_layers_never_import_adapters_or_frameworks(self) -> None:
        app_files = list(SRC_ROOT.rglob("application/*.py"))
        self.assertGreater(len(app_files), 0)
        for py_file in app_files:
            tokens = extract_import_tokens(py_file)
            violations = tokens & FORBIDDEN_IN_APPLICATION
            self.assertFalse(
                violations,
                msg=f"Violação em Application ({py_file.relative_to(SRC_ROOT)}): {violations}",
            )

    def test_bounded_contexts_do_not_couple_domains_directly(self) -> None:
        for py_file in (SRC_ROOT / "checkout" / "domain").glob("*.py"):
            self.assertNotIn(
                "payments",
                extract_import_tokens(py_file),
                msg=f"checkout/domain não pode importar payments diretamente: {py_file.name}",
            )
        for py_file in (SRC_ROOT / "checkout" / "application").glob("*.py"):
            self.assertNotIn(
                "payments",
                extract_import_tokens(py_file),
                msg=f"checkout/application deve usar PaymentGatewayPort (ACL), nunca importar payments: {py_file.name}",
            )
        for py_file in (SRC_ROOT / "payments" / "domain").glob("*.py"):
            self.assertNotIn(
                "checkout",
                extract_import_tokens(py_file),
                msg=f"payments/domain não pode importar checkout diretamente: {py_file.name}",
            )


if __name__ == "__main__":
    unittest.main()
