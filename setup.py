# setup.py helps to package the project and manage dependencies. It specifies the project name, version, description, packages to include, and the required dependencies for the project. This allows users to easily install the project and its dependencies using pip.
# it also helps to install any kind of floders as a local packagebecause here  we follow modular coding we try to import some functions from different modules.
from setuptools import setup, find_packages
setup(
    name='MedicalChatbot',      
    version='0.1',
    author='venkatesh',
    description='A medical chatbot that provides information and assistance to users.',
    packages=find_packages(),
    install_requires=[
        'langchain-community',
        'langchain-core',
        'langchain-huggingFace',
        'langchain-pinecone',
        'langchain-openrouter',
        'langchain-text-splitters',
        'sentence-transformers',
        'pinecone',
        'python-dotenv',
        'pydantic',
        'fastapi',
        'uvicorn',
        'python-multipart',
        'pypdf'
    ]
)
