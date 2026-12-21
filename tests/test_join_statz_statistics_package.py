def test_package_exports_all_functions():
    import statz

    assert callable(statz.mean)
    assert callable(statz.median)
    assert callable(statz.mode)
    assert callable(statz.value_range)
    assert set(statz.__all__) == {"mean", "median", "mode", "value_range"}


def test_functions_on_sample_data():
    import statz

    data = [1, 2, 2, 3, 4]
    assert statz.mean(data) == 2.4
    assert statz.median(data) == 2
    assert statz.mode(data) == 2
    assert statz.value_range(data) == 3
