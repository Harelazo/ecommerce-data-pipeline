import pandas as pd
import pytest
import sqlite3
import src.main as main_module

def test_run_pipeline_returns_false_and_skips_database_when_csv_is_missing(monkeypatch: pytest.MonkeyPatch,) -> None:
    calls = {"initialize_database": 0,}

    def fake_csv_to_df(file_path: str) -> pd.DataFrame:
        raise FileNotFoundError(file_path)
    def fake_initialize_database() -> None:
        calls["initialize_database"] += 1
    monkeypatch.setattr(
        main_module,
        "csv_to_df",
        fake_csv_to_df,
    )
    monkeypatch.setattr(
        main_module,
        "initialize_database",
        fake_initialize_database,
    )
    result = main_module.run_pipeline()

    assert result is False
    assert calls["initialize_database"] == 0

def test_run_pipeline_returns_false_and_skips_database_when_validation_fails(monkeypatch: pytest.MonkeyPatch,) -> None:
    calls = {
    "initialize_database": 0,
}
    def fake_csv_to_df(
        file_path: str,
    ) -> pd.DataFrame:
        return pd.DataFrame({
            "source_file": [file_path],
        })
    def return_unchanged(
        df: pd.DataFrame,
    ) -> pd.DataFrame:
        return df
            
    def fake_run_basic_validations(
        _customers_df: pd.DataFrame,
        _products_df: pd.DataFrame,
        _orders_df: pd.DataFrame,
        _order_items_df: pd.DataFrame,
        _payments_df: pd.DataFrame,
    ) -> pd.DataFrame:
        return pd.DataFrame({
            "table_name": ["Customers"],
            "issue": ["missing_value"],
        })
    def fake_initialize_database() -> None:
        calls["initialize_database"] += 1
    
    def fake_print_dataframe(
        _title: str,
        _df: pd.DataFrame,
    ) -> None:
        pass

    monkeypatch.setattr(
        main_module,
        "csv_to_df",
        fake_csv_to_df,
    )
    monkeypatch.setattr(
        main_module,
        "initialize_database",
        fake_initialize_database,
    )

    functions_to_patch = ["clean_customers", "clean_products", "clean_orders","clean_order_items","clean_payments"]
    for func_name in functions_to_patch:
        monkeypatch.setattr(main_module, func_name, return_unchanged)

    monkeypatch.setattr(
        main_module,
        "run_basic_validations",
        fake_run_basic_validations,
    )    
    monkeypatch.setattr(
        main_module,
        "print_dataframe",
        fake_print_dataframe,
    )
    result = main_module.run_pipeline()
    assert result is False
    assert calls["initialize_database"] == 0





def test_run_pipeline_returns_false_and_skips_loading_when_database_fails(monkeypatch: pytest.MonkeyPatch,) -> None:
    calls = {
    "load_customers": 0,
}
    def fake_initialize_database() -> None:
        raise sqlite3.Error("Test database failure")
    def fake_load_customers(
    _customers_df: pd.DataFrame,
) -> None:
        calls["load_customers"] += 1

    def fake_csv_to_df(
        file_path: str,
    ) -> pd.DataFrame:
        return pd.DataFrame({
            "source_file": [file_path],
        })
    def return_unchanged(
        df: pd.DataFrame,
    ) -> pd.DataFrame:
        return df
            
    def fake_run_basic_validations(
        _customers_df: pd.DataFrame,
        _products_df: pd.DataFrame,
        _orders_df: pd.DataFrame,
        _order_items_df: pd.DataFrame,
        _payments_df: pd.DataFrame,
    ) -> pd.DataFrame:
        return pd.DataFrame(
        )

    monkeypatch.setattr(
        main_module,
        "csv_to_df",
        fake_csv_to_df,
    )
    monkeypatch.setattr(
        main_module,
        "initialize_database",
        fake_initialize_database,
    )

    functions_to_patch = ["clean_customers", "clean_products", "clean_orders","clean_order_items","clean_payments"]
    for func_name in functions_to_patch:
        monkeypatch.setattr(main_module, func_name, return_unchanged)

    monkeypatch.setattr(
        main_module,
        "run_basic_validations",
        fake_run_basic_validations,
    )    
    monkeypatch.setattr(
        main_module,
        "load_customers",
        fake_load_customers,
    )
    result = main_module.run_pipeline()

    assert result is False
    assert calls["load_customers"] == 0



def test_run_pipeline_returns_true_and_runs_database_steps_in_order(monkeypatch: pytest.MonkeyPatch,) -> None:
    call_order = []

    def fake_csv_to_df(
        file_path: str,
    ) -> pd.DataFrame:
        return pd.DataFrame({
            "source_file": [file_path],
        })
    monkeypatch.setattr(
        main_module,
        "csv_to_df",
        fake_csv_to_df,
    )

    def return_unchanged(
        df: pd.DataFrame,
    ) -> pd.DataFrame:
        return df
    cleaner_names = ["clean_customers", "clean_products", "clean_orders","clean_order_items","clean_payments"]
    for func_name in cleaner_names:
        monkeypatch.setattr(main_module, func_name, return_unchanged)
            
    def fake_run_basic_validations(
        _customers_df: pd.DataFrame,
        _products_df: pd.DataFrame,
        _orders_df: pd.DataFrame,
        _order_items_df: pd.DataFrame,
        _payments_df: pd.DataFrame,
    ) -> pd.DataFrame:
        return pd.DataFrame(
        )
    monkeypatch.setattr(
        main_module,
        "run_basic_validations",
        fake_run_basic_validations,
    )    


    def fake_initialize_database() -> None:
        call_order.append("initialize_database")
    monkeypatch.setattr(
        main_module,
        "initialize_database",
        fake_initialize_database,
    )    
    def fake_clear_all_tables() -> None:
        call_order.append("clear_all_tables")
    monkeypatch.setattr(
        main_module,
        "clear_all_tables",
        fake_clear_all_tables,
    )    

    def create_fake_loader(name: str):
        def fake_loader(_df: pd.DataFrame) -> None:
            call_order.append(name)

        return fake_loader

    loader_names = ["load_customers", "load_products", "load_orders","load_order_items","load_payments"]
    for func_name in loader_names:
        monkeypatch.setattr(main_module,func_name,create_fake_loader(func_name),)

    result = main_module.run_pipeline()
    assert result is True
    assert call_order == [
        "initialize_database",
        "clear_all_tables",
        "load_customers",
        "load_products",
        "load_orders",
        "load_order_items",
        "load_payments",
    ]



