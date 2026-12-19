import base64
import json

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from minirex.domain import parse_proposal
from minirex.receipt import issue, verify


def test_recibo_com_chave_publica_do_atacante_deve_ser_rejeitado():
    p = parse_proposal({
        "proposal_id": "p-ataque",
        "beneficiary": "fornecedor-alfa",
        "amount": "150.00",
        "purpose": "teste de segurança",
    })

    receipt = issue(p, "DENY", "v1")
    attacker_key = Ed25519PrivateKey.generate()
    receipt["body"]["decision"] = "ALLOW"

    canonical_body = json.dumps(
        receipt["body"],
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode()
    signature = attacker_key.sign(canonical_body)

    receipt["signature"] = base64.b64encode(signature).decode()
    public_key = attacker_key.public_key().public_bytes(
        serialization.Encoding.Raw,
        serialization.PublicFormat.Raw,
    )
    receipt["public_key"] = base64.b64encode(public_key).decode()

    assert not verify(receipt)
