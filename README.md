# CSE 583: Software Development for Data Scientists: Python Packaging

## Takeaways

1. Why packages
2. How to lay out the directory structure
3. How to tell Python how to build our package
4. How to tell Python metadata about our package
5. How to install our packages

## Modules vs. Packages

- Module is just a python file
- Package is a collection python modules

## Directory structure

```raw
.packaging
|
|-src
|  |-package_name
|      |-__init__.py
|      |-module1.py
|      |-module2.py
|      |-...
|
|-test
|  |-test_module1.py
|  |-test_module2.py
|  |-test_...
|
|-pyproject.toml
|-README.md
|-LICENSE
```

- You **MUST** have an `__init__.py` file in your package directory
  - This file can be empty, it just needs to be present to tell Python this is a package

## pyproject.toml

- Contains
  - The information for how to build your package
  - The metadata about the package
- For more information, see: <https://packaging.python.org/en/latest/guides/writing-pyproject-toml/>

### Build system

- Many different options:
  - [setuptools](https://setuptools.pypa.io/en/latest/index.html)
  - [Hatchling](https://hatch.pypa.io/1.9/)
  - [Flit](https://flit.pypa.io/en/latest/#)
  - [PDM](https://pdm-project.org/en/latest/)
  - [uv-build](https://docs.astral.sh/uv/)
- For this class, I would recommend either setuptools or Hatchling
  - Hatchling
    - Newer
    - Better defaults
    - More reproducible package builds
  - setuptools
    - Older, more established
    - Recommended for libraries using C code
    - Used by Bryna

### Project metadata

- Required keys:
  - name
  - version
- The full list of keys can be found:
  - On the PyPA website: <https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#a-full-example>
  - Or in the documentation of your build system:
    - For Hatchling: <https://hatch.pypa.io/1.9/config/metadata/>, <https://hatch.pypa.io/1.9/config/dependency/>, <https://hatch.pypa.io/1.9/config/build/>
    - For setuptools: <https://setuptools.pypa.io/en/latest/userguide/pyproject_config.html>

## Installing our package

- Use `pip` to install your package
  - `pip install <path-to-package>`
    - Typically, run from the top level directory
      - Here it would be the packaging directory that contains the `src/` and `test/` directories as well as the `pyproject.toml`, `README.md`, and `LICENSE` files
      - `pip install .`
- Recommended to use the `-e` flag to make your package build editable
  - This is good for rapidly iterating on your package so you don't have to re-install it every time you make a change
  - `pip install -e .`
