from rootlens.data import load_dataset


def test_split_is_deterministic_and_stratified() -> None:
    first = load_dataset(test_size=0.2, random_seed=42)
    second = load_dataset(test_size=0.2, random_seed=42)

    assert first.x_train.shape == (455, 30)
    assert first.x_test.shape == (114, 30)
    assert (first.x_train == second.x_train).all()
    assert set(first.y_train) == {0, 1}

