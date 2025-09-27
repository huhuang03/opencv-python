import setup
import sys


def test__override_cmake_option_by_arg():
    sys.argv[1] = '-Daa=cc'
    rst = setup._override_cmake_option_by_arg(['-Daa=bb'])
    assert rst == ["-Daa=cc"], rst

    sys.argv[1] = '-Dbb=bb'
    rst = setup._override_cmake_option_by_arg(['-Daa=aa'])
    assert rst == ["-Daa=aa", '-Dbb=bb'], rst
