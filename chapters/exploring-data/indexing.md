---
jupytext:
  formats: md:myst
  text_representation:
    extension: .md
    format_name: myst
kernelspec:
  display_name: Python 3
  language: python
  name: python3
---

# Indexing

```{code-cell}
:tags: [remove-cell]
import os

os.chdir("../..")

import polars as pl

terns = pl.read_csv("data/2000-2023_ca_least_tern.csv")
```

:::{admonition} Learning Objectives
:class: note
After this lesson, you should be able to:

* Create lists, including ranges
* Explain what broadcasting is
* Select the columns of a data frame
* Filter the rows of a data frame
* Check (in)equality of values
* Negate or combine conditions with logic operators
:::


(sec-lists)=
## Lists

A **data structure** is a collection of data organized in a particular way. In
Python, data structures are also called **containers**, because they contain
data. Containers make working with lots of data manageable and efficient. Data
frames, introduced in the previous chapter, are an example of a two-dimensional
data structure.

A **list** is a general-purpose one-dimensional data structure. Lists are built
into Python; you don't even need to import a module in order to use them. You
can create a list by enclosing any number of comma-separated values in square
brackets `[]`, like this:

```{code-cell}
x = [10, 20, 30, 40, 50]
x
```

Lists are **ordered**, which means the values, or **elements**, have specific
positions. The first element is `10`, the second is `20`, the fifth is `50`,
and so on.

The elements of a list can be of different types, so we say lists are
**heterogeneous**. For instance, this list contains a number, a string, and
another list (with one element):

```{code-cell}
li = [8, "hello", [4.2]]
li
```

A list can have no elements, in which case we say it's **empty**. For example:

```{code-cell}
empty = []
empty
```

You can get the length of a list with the `len` function:

```{code-cell}
len(empty)
```

The `list` function converts other containers into lists. Strings are
technically containers for individual characters, so:

```{code-cell}
list("data science")
```


(indexing)=
### Indexing

So far you've learned two ways to use square brackets `[]`:

1. To select columns from a data frame, as in `terns["year"]`
2. To create lists, as in `["a", "b", 1]`

The first case is an example of **indexing**, which means getting or setting
elements of a data structure. The square brackets `[]` are Python's indexing
operator.

You can use indexing to get an element of a list based on the element's
position. Python uses **zero-based indexing**, which means the positions of
elements are counted starting from 0 rather than 1. So the first element of a
series is at position 0, the second is at position 1, and so on.

:::{note}
Many programming languages use zero-based indexing. It may seem strange at
first, but it makes some kinds of computations simpler by eliminating the need
to add or subtract 1.
:::

The indexing operator requires at least one argument, called the **index**,
which goes inside of the square brackets `[]`. The index says which elements
you want to get. For a data frame, you can use a position or a column name as
the index. For a list, you can only use a position.

As an example, consider the list `li` we created earlier:

```{code-cell}
li = [8, "hello", [4.2]]
li
```

The code to get the first element is:

```{code-cell}
li[0]
```

Likewise, to get the third element:

```{code-cell}
li[2]
```

The third element is a list too. If you want to get its first element, you can
**chain**, or repeat, the indexing operator:

```{code-cell}
li[2][0]
```

Read this code from right to left as "get the first element of the third
element of the variable `li`."

You can use a **slice** to select a range of elements. The syntax for a slice
is `lower:upper:stride`, where all of the arguments and the second colon `:`
are optional. The lower bound defaults to 0, the upper bound defaults to the
length of the list, and the stride defaults to 1. For example, to get the first
two elements:

```{code-cell}
li[:2]
```

As another example, you can use a slice to get every other element:

```{code-cell}
li[::2]
```
Negative values in a slice index backwards from the end of the list. For
instance, to get the last 2 elements:

```{code-cell}
li[-2:]
```

You can set an element of a list by assigning a value at a given index. So the
code to change the first element of `li` to the string "hi" is:

```{code-cell}
li[0] = "hi"
li
```

Indexing isn't just for lists: most of the examples in this section also apply
to series, data frames, and other data structures.


(references)=
### References

Assigning elements of a container is not without complication. Suppose you
assign a list to a variable `x` and then create a new variable `y` from `x`. If
you change an element of `y`, it will also change `x`:

```{code-cell}
x = [1, 2]
y = x
y[0] = 10
x
```

This happens because of how Python handles containers. When you create a
container, Python stores it in your computer's memory. If you then assign the
container to a variable, the variable points, or **refers**, to the location of
the container in memory. If you create a second variable from the first, both
will refer to the same location. As a result, operations on one variable will
affect the value of the other, because there's really only one container in
memory and both variables refer to it.

The example above uses lists, but other containers---such as data
frames---behave the same way. If you want to assign an independent copy of a
container to a variable rather than a reference, you need to use a function or
method to explicitly make a copy. Many containers have a `.copy` or `.clone`
method that makes a copy:

```{code-cell}
x = [1, 2]
y = x.copy()
y[0] = 10
x
```

(sec-comprehensions)=
### Comprehensions

A **list comprehension** creates a new list from the elements of an existing
list. We'll use this list to demonstrate comprehensions:

```{code-cell}
values = [10, 11, 12, -5, 13, 14]
```

If you want, for example, to add 1 to each element of the list, you can use a
comprehension to do it. Here's how:

```{code-cell}
[v + 1 for v in values]
```

In words, this code tells Python to create a new list where the elements are
`v + 1` for each element `v` in `values`. The enclosing square brackets `[]`
indicate that the result should be a list. More generally, the syntax for a
comprehension is:

```none
EXPRESSION for ELEMENT in CONTAINER
```

Replace `CONTAINER` with a data structure, `ELEMENT` with a variable name for
the elements, and `EXPRESSION` with an expression to compute (typically using
the elements).

For instance, you can also use a comprehension to compute the type of each
element in a container:

```{code-cell}
[type(v) for v in values]
```

Comprehensions can also filter out some elements based on a condition. Suppose
we only want the positive elements of the list:

```{code-cell}
[v for v in values if v > 0]
```

The syntax for a comprehension with a condition is:

```none
EXPRESSION for ELEMENT in CONTAINER if CONDITION
```

The `CONDITION` must be an expression that evaluates to `True` or `False`
(typically using the elements).

Comprehensions are an efficient way to compute (and compute on) lists. You can
also use comprehensions with Python's other built-in data structures, which
you'll learn about in {ref}`sec-built-in-data-structures`.


(sec-data-frames)=
## Selecting Columns

An excellent starting point for selecting and transforming columns in a data
frame is the `.select` method. {ref}`sec-summarizing-columns` already showed
how to select a single column by name with the indexing operator `[]`, but the
`.select` method is much more flexible. You can use it to select multiple
columns at once, by name or type, and can transform or rename them.

As with the indexing operator, you can use `.select` to select a single column
by providing the column name as an argument. Here's an example (with `.head` to
limit the output):

```{code-cell}
terns.select("year").head()
```

Unlike the indexing operator, `.select` returns a data frame rather than a
series.

You can also select multiple columns this way:

```{code-cell}
terns.select("year", "site_name").head()
```

The `.select` method is flexible because it can evaluate a **Polars
expression**: instructions for how to select or transform data. One way to
create an expression is with the `pl.col` function, which represents a column
or set of columns. So another way to select the `year` and `site_name` column
from the least terns data is:

```{code-cell}
terns.select(
    pl.col("year", "site_name")
).head()
```

An advantage of using `pl.col` is that you're not limited to selecting columns
by name: you can also select columns by type. Here's how to get only the
`Int64` and `Float64` columns in the least terns data:

```{code-cell}
terns.select(
    pl.col(pl.Int64, pl.Float64)
).head()
```

Selecting columns this way is useful for doing things like computing summaries
of only numeric columns. In fact, to compute widely-used summaries, like the
mean, all you need to do is call the corresponding method on the Polars
expression:

```{code-cell}
terns.select(
    pl.col(pl.Int64, pl.Float64).mean()
).head()
```

A third way to select columns with `pl.col` is with a pattern. Patterns are
strings, and must begin with a caret `^` and end with a dollar sign `$`. Within
a pattern, you can use `.*` as a wild card that matches any characters.

:::{note}
Technically, Polars' patterns are regular expressions, a widely-used language
for describing patterns in text. You can learn more about regular expressions
in the [Date & String Processing][dl-py-string] chapter of DataLab's
Intermediate Python workshop reader.

[dl-py-string]: https://ucdavisdatalab.github.io/workshop_intermediate_python/chapters/01_string-date-processing.html
:::

As motivation to demonstrate patterns, most of the columns with names that
start with `pred_` are categorical but currently have string elements. It would
be good to cast them to the `Categorical` type. To begin, select all of the
columns with names that start with `pred_`:

```{code-cell}
terns.select(
    pl.col("^pred_.*$")
).head()
```

There are a few columns in the result, such as `pred_eggs`, with `Int64`
elements. These columns aren't categorical, so we should exclude them before
casting. You can exclude columns from an expression with the `.exclude` method:

```{code-cell}
terns.select(
    pl.col("^pred_.*$").exclude(pl.Int64).cast(pl.Categorical)
).head()
```

To make this change permanent, we need to reassign the `terns` data frame. The
`.select` method only returns the selected columns, so assigning the result to
`terns` would mean losing all of the other columns.

Instead of using `.select`, you can use `.with_columns` to transform some
columns but return all of the columns. In all other respects, `.with_columns`
works the same way as `.select`. So to make the cast permanent:

```{code-cell}
terns = terns.with_columns(
    pl.col("^pred_.*$").exclude(pl.Int64).cast(pl.Categorical)
)

terns.head()
```

:::{tip}
In general, choose:

* `.select` if you only want to get back the selected columns.
* `.with_columns` if you want get back all of the columns.

The `.select` method is also useful for testing expressions before switching to
the `.with_columns` method.
:::


You can use columns to transform other columns. As a final example, suppose we
want to compute eggs per breeding pair and nests per breeding pair for the
least terns data. Non-predated egg counts are in the `nonpred_eggs` column and
nest counts are in the `total_nests` column. For now, we'll use the maximum
reported breeding pairs, `bp_max`, as the number of breeding pairs:

```{code-cell}
terns.select(
    pl.col("nonpred_eggs", "total_nests") / pl.col("bp_max")
).head()
```

There's also a `bp_min` column with the minimum reported breeding pairs. To be
thorough, we should compute the rates with both `bp_min` and `bp_max`, not just
`bp_max`. We'll also need to rename the resulting columns, so that each column
has a unique name. You can use the `.alias` method to rename a single column,
or the `.name.prefix` and `.name.suffix` methods, respectively, to prefix or
suffix a column's name. Let's add a suffix to the column names to identify
which breeding pair column was used:

```{code-cell}
terns.select(
    (
        pl.col("nonpred_eggs", "total_nests") / pl.col("bp_max")
    ).name.suffix("_per_bp_max"),
    (
        pl.col("nonpred_eggs", "total_nests") / pl.col("bp_min")
    ).name.suffix("_per_bp_min")
).head()
```

:::{seealso}
Much more is possible with Polars expressions and the `.select` and
`.with_columns` methods. See the [Polars User Guide][pl-guide] for details.

[pl-guide]: https://docs.pola.rs/user-guide/concepts/expressions-and-contexts/
:::


(comparisons)=
## Comparison Operators

Besides arithmetic, you an also use Python to compare values. Programming tasks
often involve comparing values. Use **comparison operators** to do so:

| Operator | Meaning                  |
| :------: | :----------------------- |
| `<`      | less than                |
| `>`      | greater than             |
| `<=`     | less than or equal to    |
| `>=`     | greater than or equal to |
| `==`     | equal to                 |
| `!=`     | not equal to             |

Notice that the "equal to" operator is two equal signs. This is to distinguish
it from the assignment `=` operator.

Here are a few examples:

```{code-cell}
1.5 < 3
```

```{code-cell}
"a" > "b"
```

```{code-cell}
3 == 3.14
```

```{code-cell}
"hi" == "hi"
```

When you make a comparison, Python returns a **Boolean value**. There are only
two possible Boolean values: `True` and `False`. Booleans are commonly used for
expressions with yes-or-no responses.

Boolean values are values, so you can use them in other computations. For
example:

```{code-cell}
True
```

```{code-cell}
True == False
```

:::{tip}
Python supports chained comparisons. For example, if you want to test whether
`x` is between `1` and `2`, you can write:
```python
1 < x < 2
```

This is **syntactic sugar** (a shortcut) for a longer expression:
```python
1 < x and x < 2
```

You can use any of the comparison operators in chained comparisons, and Python
will implicitly combine each comparison with `and`.
:::


## Filtering Rows

Filtering the rows of a data frame is the counterpart selecting columns. The
`.filter` method filters rows based on one or more **conditions**: expressions
that evaluate to a series of Boolean values.

As an example, suppose we want to find all sites in the least terns data where
the number of nests in the `total_nests` column is greater than 5. Here's the
code:

```{code-cell}
terns.filter(pl.col("total_nests") > 5).head()
```

If we only want the site names, we can chain this with a call to `.select` and
use the `.unique` method on the `site_name` column:

```{code-cell}
terns.filter(
    pl.col("total_nests") > 5
).select(
    pl.col("site_name").unique()
)
```

We can conclude that there are 40 sites that had at least 5 nests at some
point.


## Logic Operators

Series with Boolean elements, such as conditions, can be inverted or combined
with logic operators. All of the logic operators broadcast to series elements.
For demonstration, we'll use the following series:

```{code-cell}
x1 = pl.Series([True, False, True, False])
x2 = pl.Series([True, True, False, False])
```

The **NOT operator** `~` inverts values, so `True` becomes `False` and `False`
becomes `True`:

```{code-cell}
~x1
```

The **OR operator** `|` combines two values, returning `True` unless both
values are `False`:

```{code-cell}
x1 | x2
```

The **AND operator** `&` combines two values, returning `False` unless both
values are `True`:

```{code-cell}
x1 & x2
```

:::{caution}
The logic operators `~`, `|`, and `&` only work on Polars series, NumPy arrays,
and other homogeneous data structures. If you use them on Python's built-in
`bool` values, Python will return an unexpected result or produce an error.

Python instead uses the keywords `not`, `or`, and `and` as the respective logic
operators on `bool` values. Polars, NumPy, and other packages don't use these
keywords because their behavior can't be customized for data structures.
:::


### Multiple Conditions

As a final example, let's filter the least terns data with multiple conditions.
We'll get all rows for 2023 where there were at least 10 fledglings reported.
We'll use the `fl_min` column for the minimum reported fledgling count. Here's
the call to `.filter`:

```{code-cell}
terns.filter(
    (pl.col("year") == 2023) &
    (pl.col("fl_min") > 10)
)
```

This gives us 14 sites with at least 10 fledglings in 2023. Notice that we had
to put the conditions in parentheses `()` so that Python gets the order of
operations right.


## Exercises

### Exercise

Python's `range` function offers another way to create a sequence of numbers.
Read the help file for this function.

1. Create an example range. How does this differ from a list?
2. Describe the three arguments that you can use in `range`. Give examples of
  each.
% 3. Convert one of those ranges to a list and print it to screen. What changes
%    in the way Python represents this sequence?

### Exercise

1.  Create a new data frame from the least terns data with the following
    characteristics:
      * Each entry's year is between 2010 and 2019 (inclusive).
      * Each entry reports at least 100 breeding pairs.
      * The columns are `year`, `site_name`, `bp_min`, `bp_max`,
        `total_nests`.

    Use this data frame for the remaining questions.

2.  Count the number of entries for each site. How many sites have at least 100
    breeding pairs across all 10 years?

3.  Which site-year combination has the highest number of nests?
