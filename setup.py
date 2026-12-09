from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT = '-e .'
def get_requirements(file_path:str) -> List[str]:
    """
        This function will return the list of requirements 

    """
    req = []
    with open(file_path) as file_obj:
        req = file_obj.readlines()
        req = [reqq.replace("\n", "") for reqq in req]

        if HYPHEN_E_DOT in req:
            req.remove(HYPHEN_E_DOT)    
    return req

setup(
    name="mlproject",
    version='0.0.1',
    author='Mahesh kumar acharya',
    author_email='epicc668@gmail.com',
    packages= find_packages(),
    install_requires= get_requirements('requirements.txt')
)