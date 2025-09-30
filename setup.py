from setuptools import setup, Extension
import numpy

# Define the extension module
ext = Extension(
    'libszm',
    sources=['szm.c'],
    include_dirs=[numpy.get_include()],
    language='c++',
    extra_compile_args=['-std=c++11', '-O3']
)

setup(
    name='libszm',
    ext_modules=[ext],
    zip_safe=False
)