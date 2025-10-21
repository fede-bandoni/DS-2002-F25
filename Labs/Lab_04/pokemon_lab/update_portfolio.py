#!/usr/bin/env python3
import os
import sys
import pandas as pd
import json

def _load_lookup_data(lookup_dir):
    all_lookup_df = []

    for filename in os.listdir(lookup_dir):
        if filename.endswith(".json"):
            filepath = os.path.join(lookup_dir, filename)
            with open(filepath, "r") as f:
                data = json.load(f)

            # Flatten the JSON
            df = pd.json_normalize(data["data"])

            # Safely compute market value
            df["card_market_value"] = (
                df.get("tcgplayer.prices.holofoil.market", 0)
                .fillna(df.get("tcgplayer.prices.normal.market", 0))
                .fillna(0.0)
            )

            # Rename relevant columns
            df = df.rename(
                columns={
                    "id": "card_id",
                    "name": "card_name",
                    "number": "card_number",
                    "set.id": "set_id",
                    "set.name": "set_name",
                }
            )

            # Keep only the columns we need
            required_cols = [
                "card_id",
                "card_name",
                "card_number",
                "set_id",
                "set_name",
                "card_market_value",
            ]

            # Add missing columns if any
            for col in required_cols:
                if col not in df.columns:
                    df[col] = None

            all_lookup_df.append(df[required_cols].copy())

    if not all_lookup_df:
        return pd.DataFrame(columns=[
            "card_id","card_name","card_number","set_id","set_name","card_market_value"
        ])

    lookup_df = pd.concat(all_lookup_df, ignore_index=True)
    lookup_df = lookup_df.sort_values("card_market_value", ascending=False)
    lookup_df = lookup_df.drop_duplicates(subset=["card_id"], keep="first")

    return lookup_df

def _load_inventory_data(inventory_dir):
    inventory_data = []
    for filename in os.listdir(inventory_dir):
        if filename.endswith(".csv"):
            filepath = os.path.join(inventory_dir, filename)
            inventory_data.append(pd.read_csv(filepath))

    if not inventory_data:
        return pd.DataFrame()

    inventory_df = pd.concat(inventory_data, ignore_index=True)
    inventory_df["card_id"] = inventory_df["set_id"].astype(str) + "-" + inventory_df["card_number"].astype(str)
    return inventory_df


def update_portfolio(inventory_dir, lookup_dir, output_file):
    lookup_df = _load_lookup_data(lookup_dir)
    inventory_df = _load_inventory_data(inventory_dir)

    if inventory_df.empty:
        print("Error: Inventory data is empty.", file=sys.stderr)
        pd.DataFrame(columns=[
            "index","card_id","card_name","set_name","card_market_value"
        ]).to_csv(output_file, index=False)
        return

    for col in ["card_id", "card_name", "set_name", "card_market_value"]:
        if col not in lookup_df.columns:
            lookup_df[col] = None

    merged = pd.merge(
        inventory_df,
        lookup_df[["card_id", "card_name", "set_name", "card_market_value"]],
        on="card_id",
        how="left"
    )


    merged["card_market_value"] = merged["card_market_value"].fillna(0.0)
    merged["set_name"] = merged["set_name"].fillna("NOT_FOUND")

    merged["index"] = (
        merged["binder_name"].astype(str) + "-" +
        merged["page_number"].astype(str) + "-" +
        merged["slot_number"].astype(str)
    )

    final_cols = [
        "index","card_id","card_name","set_name","card_market_value",
        "binder_name","page_number","slot_number"
    ]

    for col in final_cols:
        if col not in merged.columns:
            merged[col] = None

    merged[final_cols].to_csv(output_file, index=False)
    print(f"Portfolio updated successfully: {output_file}")


def main():
    update_portfolio("./card_inventory/", "./card_set_lookup/", "card_portfolio.csv")

def test():
    update_portfolio("./card_inventory_test/", "./card_set_lookup_test/", "test_card_portfolio.csv")


if __name__ == "__main__":
    print("Running in Test Mode...", file=sys.stderr)
    test()
