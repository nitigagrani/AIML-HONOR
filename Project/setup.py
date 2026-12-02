from setuptools import setup, find_packages
setup(name="enterprise-kg-retrieval", version="0.1.0",
      description="Enterprise knowledge graph and semantic retrieval pipeline",
      package_dir={"": "src"}, packages=find_packages("src"),
      python_requires=">=3.10",
      install_requires=["numpy", "pandas", "scikit-learn", "numba", "h5py"])
