def test_package_exposes_first_last_count():
    import listx
    assert callable(listx.first)
    assert callable(listx.last)
    assert callable(listx.count)
    assert listx.first([1, 2, 3]) == 1
    assert listx.last([1, 2, 3]) == 3
    assert listx.count([1, 2, 3]) == 3


def test_first_last_count_agree_on_same_list():
    import listx
    items = ["a", "b", "c"]
    assert listx.first(items) == "a"
    assert listx.last(items) == "c"
    assert listx.count(items) == 3


def test_all_module_tests_pass_together():
    import listx
    from listx.first import first
    from listx.last import last
    from listx.count import count
    items = [10, 20, 30]
    assert listx.first(items) == first(items)
    assert listx.last(items) == last(items)
    assert listx.count(items) == count(items)
