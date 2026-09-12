import marimo

__generated_with = "0.24.2"
app = marimo.App(
    width="medium",
    app_title="Chapter 01: Understanding Fundamental Concepts in Statistics!!!",
)

with app.setup:
    import marimo as mo
    import polars as pl


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Chapter 01: Understanding Fundamental Concepts in Statistics!!!
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Copyright 2026 - [Joshua Starmer](https://github.com/StatQuest)

    > The original Google Colab notebook is [here](https://colab.research.google.com/github/StatQuest/sigs/blob/main/chapter_01/chapter_01_py.ipynb?pli=1)

    In this notebook, we'll learn how to:

    - Load data, the apples for sale at every single **Spend-n-Save** store, from a file.
    - Calculate the **Population Mean** and **Population Standard Deviation** from the **Spend-n-Save** data.
    - Randomly select a subset of the data in the file and use it to calculate the **Estimated Mean** and the **Estimated Standard Deviation**.
    - Compare the **Population Mean** to the **Estimated Mean** and the **Population Standard Deviation** to the **Estimated Standard Deviation**.
    - Compare the **Estimated Standard Deviation** calculated by dividing with $n-1$ vs $n$.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Loading data from a file

    Just like **'Squatch** does in the book, we're going to calculate the **Population Mean** and **Population Standard Deviation** for the number of apples for sale at every single **Spend-n-Save** store.

    > Throughout these notebooks, we will use [Polars](https://pola.rs), an open-source library for data manipulation, known for being one of the fastest data processing solutions on a single machine. It features a well-structured, typed API that is both expressive and easy to use.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### The `spend_n_save` DataFrame
    """)
    return


@app.cell
def _():
    DATA_URL = r"https://raw.githubusercontent.com/StatQuest/sigs/refs/heads/main/chapter_01/spend_n_save.txt"

    spend_n_save = pl.read_csv(
        source=DATA_URL,  # Polars can read files from the web
        separator="\t",  # `read_csv` (comma separated values) can read any delimited (separated) data
    ).rename(
        mapping={
            "id": "store_id",
            "num.apples": "num_apples",
        }  # it's common (and good) practice to use `snake_case` for variables in data work
    )

    # If you are new to Polars, the proper way of "chaining" operations is by method chaining (like above) instead of re-assigning the variable like so:
    # spend_n_save = pl.read_csv(...)
    # spend_n_save = spend_n_save.rename(...)

    spend_n_save
    return (spend_n_save,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    In Marimo notebooks, the last object in a cell will be rendered in the UI (user interface), with certain objects like DataFrames (`polars`, `pandas`, etc.) get a special view. We can see from this view the columns of our DataFrame, the columns' types, and visuals depending on the columns' data type. For **integers** (`i64` in `polars`), Marimo shows the distribution of our values (more on that later). We can see just from this view that the table has **5,123 rows** & **2 columns**!

    Now we will calculate the **Population Mean** and the **Population Standard Deviation**.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Calculating the **Population Mean** and **Population Standard Deviation**

    **NOTE:** The equation for the **Population Mean** is the same as the equation for the **Estimated Mean**, the only difference is that for the **Population Mean**, we use data from the entire population and for the **Estimated Mean**, we only use a subset of the data.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    You can think of `polars` dataframes as a table, and tables are a collection of columns. Columns are pretty much just lists with names and a uniform data type. Polars calls these `Series`. While `polars` has many methods of working with the whole table/DataFrame, we can also just work on individual columns, which is what we will do for the rest of this notebook.
    """)
    return


@app.cell
def _(spend_n_save):
    num_apples = spend_n_save.get_column("num_apples")
    num_apples
    return (num_apples,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### The Population Mean

    Polars has many built-in methods for statistical work:
    """)
    return


@app.cell
def _(num_apples):
    pop_mean = num_apples.mean()
    pop_mean
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### The Population Standard Deviation

    Yes, Polars can do that too:

    > Polars has a single Standard Deviation method, and we control the denominator with the Degrees of Freedom argument, `ddof`. The denominator is always the number of values minus `ddof`. For the **Population Standard Deviation** we divide by $N$, the size of the whole population, so we set `ddof=0`. Estimating from a sample is far more common, so the `polars` default is `Series.std(ddof=1)`, which divides by $n-1$.
    """)
    return


@app.cell
def _(num_apples):
    pop_sd = num_apples.std(ddof=0)
    pop_sd
    return (pop_sd,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### **BAM!**

    Now let's learn how to calculate the **Estimated Mean** and the **Estimated Standard Deviation**.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Calculating the **Estimated Mean** and the **Estimated Standard Deviation** with a randomly selected subset of the data

    Now that we know how to calculate the **Population Mean** and the **Population Standard Deviation**, let's learn how to calculate an **Estimated Mean** and an **Estimated Standard Deviation**.

    The first thing we'll do is randomly select 5 values from the dataset. Specifically, we want to randomly select 5 values representing the number of apples for sale at a store. We can do this with the following:

    > Note that we set a seed value for reproducibility. You can play around with the value to see the `rand_sample` and its dependents change values.
    """)
    return


@app.cell(hide_code=True)
def _():
    seed_widget = mo.ui.number(value=42, label="Seed")
    seed_widget
    return (seed_widget,)


@app.cell
def _(seed_widget):
    SEED = int(seed_widget.value)  # pyrefly: ignore
    return (SEED,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Our random sample
    """)
    return


@app.cell
def _(SEED, num_apples):
    rand_sample = num_apples.sample(n=5, seed=SEED)
    rand_sample
    return (rand_sample,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### The Estimated Mean

    Now that we have our sample from 5 randomly selected **Spend-n-Save** stores, we can calculate the estimated mean with the `mean()` function, just like before.
    """)
    return


@app.cell
def _(rand_sample):
    estimated_mean = rand_sample.mean()
    estimated_mean
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### The Estimated Standard Deviation

    > Note we do not set a value for `.std()` because the `polars` default for Degrees of Freedom is `1` which is the value we use for **Estimated Standard Deviation**.
    """)
    return


@app.cell
def _(rand_sample):
    estimated_sd = rand_sample.std()
    estimated_sd
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### **DOUBLE BAM!!**

    Now let's get a sense for why the **Population Standard Deviation** is calculated with a slightly different formula than the **Estimated Standard Deviation**.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## See why dividing by $n$ results in a biased estimate and dividing by $n - 1$ is unbiased

    Recall from the book:

    **Population Standard Deviation**

    $$\sigma = \sqrt{\frac{\sum_{i=1}^{N} (x_i - \mu)^2}{N}}$$

    Where:
    - $\sigma$ is the population standard deviation
    - $x_i$ is each individual value in the data set
    - $\mu$ is the population mean
    - $N$ is the total number of data points

    **Sample Standard Deviation**

    $$s = \sqrt{\frac{\sum_{i=1}^{n} (x_i - \bar{x})^2}{n - 1}}$$

    Where:
    * $s$ is the sample standard deviation
    * $x_i$ is each individual value in the sample
    * $\bar{x}$ is the sample mean (pronounced "x-bar")
    * $n$ is the total number of data points in the sample

    Other than replacing the **Population Mean**, $\mu$, with the **Estimated Mean**, $\bar{x}$, the big difference is in the denominator:
    - The **Population Standard Deviation** has $N$, the total number of measurements in the population,
    - The **Estimated Standard Deviation** has $n - 1$, where $n$ is the number of measurements in the sample.

    The reason the denominators are different, in theory, is because dividing by $n$ in the **Estimated Standard Deviation** will, on average, result in an underestimate of the **Population Standard Deviation**, and dividing by $n-1$ corrects for this bias.

    So, let's see if this theory is actually true. We'll do this by selecting a bunch of samples, each with 5 randomly selected measurements (number of apples for sale by store) and calculate the Standard Deviation both ways: using $n$ in the denominator and using $n-1$ in the denominator.
    """)
    return


@app.cell
def _():
    # This is how many times we'll select a sample of random values
    MAX_SAMPLES = 1000
    return (MAX_SAMPLES,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Because we are going to be working with multiple vectors/Series/table columns, we'll work with the original DataFrame instead of the `num_apples` Series.

    > Look at the Appendix at the end of the notebook for a detailed explanation of the code in the cell below.
    """)
    return


@app.cell
def _(MAX_SAMPLES, SEED, spend_n_save):
    # `list.sample()` takes a `seed`, but it applies that one seed to every row and hands back 1,000 copies of the same sample. Seeding the global generator instead keeps each row's draw independent while still making the cell reproducible.
    pl.set_random_seed(SEED)

    samples = spend_n_save.select(
        num_apples_samples=pl.col("num_apples")
        .implode()
        .repeat_by(MAX_SAMPLES)
        .explode(empty_as_null=True)
        .list.sample(5)
        .list.sort()
    ).with_columns(
        n=pl.col("num_apples_samples").list.std(ddof=0),
        n_minus_1=pl.col("num_apples_samples").list.std(),
    )

    samples
    return (samples,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Results
    """)
    return


@app.cell
def _(samples):
    avg_sd_n_minus_1 = samples.get_column("n_minus_1").mean()
    avg_sd_n = samples.get_column("n").mean()
    return avg_sd_n, avg_sd_n_minus_1


@app.cell(hide_code=True)
def _(avg_sd_n, avg_sd_n_minus_1, pop_sd):
    mo.md(f"""
    SD Type | Value
    --------|--------
    **Population**|**{round(pop_sd, 4)}**
    Average (n-1)|{round(avg_sd_n_minus_1, 4)}
    Average (n)|{round(avg_sd_n, 4)}

    We can see, on average, when we just have $n$ in the denominator, we underestimate the **Population Standard Deviation** more than when we have $n-1$ in the denominator.

    > Notice that the $n-1$ average is still below the **Population Standard Deviation**.
    > That is expected, not a bug in the simulation. Dividing by $n-1$ makes the estimated
    > **variance** unbiased, and taking the square root of an unbiased variance does not
    > give you an unbiased Standard Deviation. For samples of 5 the leftover gap is about
    > 6%. The lesson still holds: $n-1$ lands much closer than $n$ does.

    ### **TRIPLE BAM!!!**
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Appendix
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### The `samples` DataFrame calculation

    Let's go step-by-step through exactly what happens in the cell where we built the `samples` table.

    The original notebook runs a Python `for` loop 1,000 times and creates a fresh sample on each pass. We hand the whole computation to Polars' engine as a single expression instead. That is the idiomatic shape for Polars code: describe the result you want, and let the engine work out how to get it. Here the result is a table where **one row is one sample**, so Polars can calculate all 1,000 Standard Deviations in one pass.

    The cells below run that same chain on 10 samples instead of 1,000, so the intermediate tables are small enough to read.

    Reading the chain from `pl.col("num_apples")` outward:
    """)
    return


@app.cell
def _():
    # Every intermediate table below holds the full 5,123-value pool once per sample. At MAX_SAMPLES that is more bytes than Marimo will render in the UI, so the walkthrough uses 10.
    DEMO_SAMPLES = 10
    return (DEMO_SAMPLES,)


@app.cell
def _(spend_n_save):
    spend_n_save.select(
        num_apples_samples=pl.col("num_apples")
    )  # we just rename the column at this point
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    1. `.implode()` collapses the 5,123 separate apple counts into **one** value: a single list holding all 5,123 numbers. That list is the pool we draw samples from:
    """)
    return


@app.cell
def _(spend_n_save):
    _df = spend_n_save.select(num_apples_samples=pl.col("num_apples").implode())

    _df
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    2. `.repeat_by()` makes one copy of that pool per sample we want. We now have a single row holding a list of lists.

    > You can click on the cell in the table output below to better see the list of lists.
    """)
    return


@app.cell
def _(DEMO_SAMPLES, spend_n_save):
    _df = spend_n_save.select(
        num_apples_samples=pl.col("num_apples")
        .implode()  # step 1
        .repeat_by(DEMO_SAMPLES)  # step 2
    )

    _df
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    3. `.explode()` unpacks that outer list so each inner list becomes its own row. Every row is a full copy of the pool. We pass `empty_as_null=True` because that will be the standard in Polars 2.0.
    """)
    return


@app.cell
def _(DEMO_SAMPLES, spend_n_save):
    _df = spend_n_save.select(
        num_apples_samples=pl.col("num_apples")
        .implode()  # step 1
        .repeat_by(DEMO_SAMPLES)  # step 2
        .explode(empty_as_null=True)  # step 3
    )

    _df
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    4. `.list.sample(5)` draws 5 values from each row's pool. Each row draws on its own, so every row ends up a different sample of 5 stores, exactly what the loop produced.
    """)
    return


@app.cell
def _(DEMO_SAMPLES, spend_n_save):
    _df = spend_n_save.select(
        num_apples_samples=pl.col("num_apples")
        .implode()  # step 1
        .repeat_by(DEMO_SAMPLES)  # step 2
        .explode(empty_as_null=True)  # step 3
        .list.sample(5)  # step 4
    )

    _df
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    5. `.list.sort()` sorts the 5 values inside each sample. Standard Deviation ignores order, so this is purely to make the table readable.
    """)
    return


@app.cell
def _(DEMO_SAMPLES, spend_n_save):
    _df = spend_n_save.select(
        num_apples_samples=pl.col("num_apples")
        .implode()  # step 1
        .repeat_by(DEMO_SAMPLES)  # step 2
        .explode(empty_as_null=True)  # step 3
        .list.sample(5)  # step 4
        .list.sort()  # step 5
    )

    _df
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Then `.list.std(ddof=0)` and `.list.std()` calculate both Standard Deviations. The key idea is that every `list.*` method works **across the values inside a row**, not down the column. So `list.std()` gives us one Standard Deviation per sample, rather than a single number for the whole column.
    """)
    return


@app.cell
def _(DEMO_SAMPLES, spend_n_save):
    _df = spend_n_save.select(
        num_apples_samples=pl.col("num_apples")
        .implode()
        .repeat_by(DEMO_SAMPLES)
        .explode(empty_as_null=True)
        .list.sample(5)
        .list.sort()
    ).with_columns(  # `.select`, like the SQL SELECT statement, drops any column you don't name. `.with_columns` keeps them and adds to them
        # Each named parameter here (n=..., n_minus_1=...) creates a new column in the table
        n=pl.col("num_apples_samples").list.std(ddof=0),
        n_minus_1=pl.col("num_apples_samples").list.std(),
    )

    _df
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### A note on the seed

    Earlier we passed `seed=SEED` straight to `num_apples.sample()`. We can't do that in the `samples` calculation. `.list.sample(5, seed=SEED)` applies the same seed to every row, so all 1,000 rows come back identical and the demonstration falls apart.

    `pl.set_random_seed()` is the way around it. It seeds the generator Polars draws from globally, so every row still gets its own independent sample, but re-running the cell reproduces the same 1,000 samples. It has to live in the same cell as the sampling: Marimo decides run order from which variables a cell reads, and a seed set in some other cell leaves nothing for Marimo to order against.
    """)
    return


if __name__ == "__main__":
    app.run()
