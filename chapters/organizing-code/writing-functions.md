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

# Writing Functions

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

* Write functions to organize and encapsulate reusable code
:::


(functions)=
## Functions

The main way to interact with Python is by calling functions, which was first
explained back in {ref}`calling-functions`. This section explains how to write
your own functions.

First, a review of what functions are and some of the vocabulary associated
with them:

* **Parameters** are placeholder variables for inputs.
    + **Arguments** are the actual values assigned to the parameters in a call.
* The **return value** is the output.
* **Calling** a function means using a function to compute something.
* The **body** is the code inside.

It's useful to think of functions as factories, meaning arguments go in and a
return value comes out. Here's a visual representation of the idea for a
function `f`:

```{image} /images/functions.png
:alt: A diagram which shows arguments go into a function and a return value comes out.
```

A function definition begins with the `def` keyword, followed by:

* The name of the function
* A list of parameters surrounded by parentheses
* A colon `:`

A function can have any number of parameters. Code in the body of the function
must be indented by 4 spaces. Use the `return` keyword to return a result. The
`return` keyword causes the function to return a result immediately, without
running any subsequent code in its body.

For example, let's create a function that detects negative numbers. It should
take a series of numbers as input, compare them to zero, and then return the
logical result from the comparison as output. Here's the code to do that:

```{code-cell}
def is_negative(x):
    return x < 0
```

The name of the function, `is_negative`, describes what the function does and
includes a verb. The parameter `x` is the input. The return value is the result
of `x < 0`.

:::{tip}
Choosing descriptive names is a good habit. For functions, that means choosing
a name that describes what the function does. It often makes sense to use verbs
in function names.
:::

Any time you write a function, the first thing you should do afterwards is test
that it actually works. Try the `is_negative` function on a few test cases:

```{code-cell}
import polars as pl

x = pl.Series([5, -1, -2, 0, 3])

is_negative(6)
```

```{code-cell}
is_negative(-1.1)
```

```{code-cell}
is_negative(x)
```

Notice that the parameter `x` inside the function is different from the
variable `x` you created outside the function. Remember that parameters and
variables inside of a function are separate from variables outside of a
function.

Recall that a default argument is an argument assigned to a parameter if no
argument is assigned in the call to the function. You can use `=` to assign
default arguments to parameters when you define a function with the `def`
keyword.

For example, suppose you want to write a function that gets the largest values
in a series. You can make a parameter for the number of values to get, with a
default argument of `5`. Here's the code and some test cases:

```{code-cell}
def get_largest(x, n = 5):
    return x.sort(descending=True).head(n)

y = pl.Series([-6, 7, 10, 3, 1, 15, -2])

get_largest(y, 3)
```

```{code-cell}
get_largest(y)
```

:::{tip}
The `return` keyword causes a function to return a result immediately, without
running any subsequent code in its body. So before the end of the function, it
only makes sense to use `return` from inside of
{ref}`sec-conditional-statements`.
:::

A function returns one object, but sometimes computations have multiple
results. In that case, return the results in a container such as a tuple or
list.

For example, let's make a function that computes the mean and median for a
vector. We'll return the results in a tuple:

```{code-cell}
def compute_mean_med(x):
    m1 = x.mean()
    m2 = x.median()
    return m1, m2

compute_mean_med(pl.Series([1, 2, 3, 1]))
```


:::{tip}
Before you write a function, it's useful to go through several steps:

1. Write down what you want to do, in detail. It can also help to
   draw a picture of what needs to happen.

2. Check whether there's already a built-in function. Search online and in the
   Python documentation.

3. Write the code to handle a simple case first. For data science
   problems, use a small dataset at this step.
:::


Functions are the building blocks for solving larger problems. Take a
divide-and-conquer approach, breaking large problems into smaller steps. Use a
short function for each step. This approach makes it easier to:

* Test that each step works correctly.
* Modify, reuse, or repurpose a step.
