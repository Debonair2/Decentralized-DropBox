from scripts.utils import get_account,export_contract
from brownie import DecentralizedStorage

import utils.transport
import utils.session
def deploy(export=False):
    account = get_account()
    contract = DecentralizedStorage.deploy({
        "from":account
    })
    if export:
        export_contract(contract)

def main():
    deploy(export=True)