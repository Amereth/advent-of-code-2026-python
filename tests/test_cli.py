from aoc import cli


def test_templates_render():
    day = cli.DAY_TEMPLATE.format(year=cli.YEAR, day=3)
    test = cli.TEST_TEMPLATE.format(day=3)
    compile(day, "day03.py", "exec")
    compile(test, "test_day03.py", "exec")
    assert "from aoc.days import day03 as day" in test
