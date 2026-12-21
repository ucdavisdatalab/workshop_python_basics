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

(getting-started)=
# Getting Started

```{code-cell}
:tags: [remove-cell]
import os

os.chdir("..")
```

:::{admonition} Learning Objectives
:class: note
After this lesson, you should be able to:

* Run code in a Python console (in JupyterLab)
* Create variables
* Call functions
:::


## Why Python?

:::{admonition} Why should you use a programming language?
:class: note
Code you write is **reproducible**: you can share it with someone else, and if
they run it with the same inputs, they'll get the same results. By writing
code, you create an unambiguous record of every step taken in your analysis.
This is one of the major advantages of programming languages over
point-and-click software like *Tableau* or *Microsoft Excel*.

Another advantage of writing code is that it's often **reusable**. This means
you can:

* Automate repetitive tasks within an analysis
* Recycle code from one analysis into another
* Package useful code for distribution to your colleagues or the general
  public
:::

**[Python][]** is a general-purpose programming language used in wide range of
disciplines and industries. Its generality and popularity make knowing Python a
valuable skill. Compared to other programming languages, some of Python's
particular strengths are its:

* Easy-to-read syntax
* Interactive interpreter and debugger
* Idioms and culture that encourage explicit, straightforward code
* Over 635,000 community-developed **packages**: reusable bundles of code,
  often accompanied by documentation, examples, or data sets
* Flexible support for many different programming abstractions and paradigms

[Python]: https://www.python.org/

The main way you'll interact with Python is by writing Python code or
**expressions**. We'll explain more soon, but first we need to install some
packages that are critical for data science.

:::{note}
The term "Python" can mean the Python language (the code) or the Python
interpreter (the software which runs the code). Most of the time, the meaning
is clear from the context, but we'll be explicit in cases where the distinction
is important.
:::


(sec-packages)=
### Packages for Data Science

:::{important}
We recommend using [Pixi][] to install and manage Python and Python packages.

[Pixi]: https://pixi.sh/

Parts of this workshop require that you have Pixi installed on your computer
and are familiar with how to use it. If you need a refresher, see DataLab's
[Installing Software with Pixi][dl-pixi] workshop reader.

[dl-pixi]: https://ucdavisdatalab.github.io/workshop_installing_software/
:::

Python is general-purpose programming language, so data structures and
functions specialized for research computing are not built-in. Instead, the
community provides these through packages. Nevertheless, and to the community's
credit, Python is a leading language for research computing and data science.
This section introduces some of the fundamental packages for research
computing.

[NumPy][] provides $n$-dimensional arrays (such as vectors and matrices) and a
broad collection of mathematical functions. NumPy is the primary way to do
linear algebra efficiently in Python. Many other packages depend on or are
compatible with NumPy.

[NumPy]: https://numpy.org/

For data science, **data frames**, which represent tables of data, are another
fundamental data structure. Several competing packages provide data frames and
related functions:

* [Pandas][] is the oldest and most widely-used data frame package. It provides
  a broad set of features but also has many quirks. Pandas is generally less
  efficient than other packages in terms of compute time and memory usage.
* [Polars][] is specifically designed to be efficient, prevent bugs, and
  present a consistent programming interface. Polars is what we currently
  recommend for most people.
* [DuckDB][] treats data frames as tables in a database. This makes DuckDB
  extremely efficient and also means all operations on DuckDB data frames must
  be written in Structured Query Language (SQL) rather than Python. If you're
  comfortable with SQL or need to work with big data (hundreds of gigabytes or
  more), DuckDB is a good choice.
* [Ibis][] provides data frames that can use any of the other packages
  under-the-hood. Ibis uses DuckDB by default, so it has similar efficiency but
  a Python programming interface (SQL is also supported).

We'll use Polars, because it's substantially more efficient than Pandas and
provides early warnings for certain kinds of common mistakes.

[Pandas]: https://pandas.pydata.org/
[Polars]: https://pola.rs/
[DuckDB]: https://duckdb.org/
[Ibis]: https://ibis-project.org/

Other notable packages for research computing in Python:

* [Jupyter][] provides interactive notebooks and **IPython**, a more
  convenient command-line prompt for Python.
* [SciPy][] provides even more mathematical functions, to supplement NumPy.
* [Matplotlib][] provides a rich collection of visualization functions and is
  the foundation for many data visualization packages.
* [statsmodels][] provides functions to fit statistical models (where the focus
  is inference and interpretability).
* [scikit-learn][] provides functions to fit machine learning models (where the
  focus is prediction). The package's excellent documentation also provides a
  light but practical introduction to the models.

This is by no means an exhaustive list. You're likely to encounter many more
packages as you learn and use Python.

[Jupyter]: https://jupyter.org/
[SciPy]: https://scipy.org/
[Matplotlib]: https://matplotlib.org/
[statsmodels]: https://www.statsmodels.org/
[scikit-learn]: https://scikit-learn.org/

:::{important}
To follow along with this chapter and the next, you'll need an environment with
Python, Jupyter, NumPy, and Polars.

You can use Pixi to create a project directory called `python_basics` with a
suitable environment. Open a terminal (such as Terminal or Git Bash) and run:

```none
pixi init python_basics
cd python_basics
pixi add python jupyter numpy polars plotnine
```

After creating the environment, to launch JupyterLab in the enviroment, run:

```none
pixi run jupyter lab
```
:::


## The JupyterLab Interface

There are many different ways to edit and run Python code, but we'll use
JupyterLab. JupyterLab is an **integrated development environment** (IDE),
which means it's a comprehensive program for writing, editing, searching, and
running code. You can do all of these things without JupyterLab, but JupyterLab
makes the process easier.

The first time you open JupyterLab, you'll see a window that looks like this:

```{figure} /images/jupyterlab_startup.png
---
name: fig-jl-startup
alt: A window with two sections. The section on the left lists files in a
  directory. The section on the right is titled "Launcher" and has buttons to
  launch notebooks and consoles for Python and other languages.
---

The JupyterLab startup screen.
```

Don't worry if the text in the panes isn't exactly the same on your computer;
it depends on your operating system and version of JupyterLab.

Start by opening up a Python **console**. In JupyterLab, look for the "Python
3" button in the "Console" section of the pane on the right. If there are
multiple Python 3 buttons, click on the one that mentions "IPython" or
"ipykernel":

```{figure} /images/jupyterlab_console_button.png
---
name: fig-jl-startup-console-button
alt: A window with two sections. The section on the left lists files in a
  directory. The section on the right is titled "Launcher" and has buttons to
  launch notebooks and consoles for Python and other languages. The Python 3
  console button is highlighted.
---
The JupyterLab startup screen with the console button highlighted.
```

The console is a interactive, text-based interface to Python. If you enter a
Python expression in the console, Python will compute and display the result.
After you open the console, your window should look like this:

```{figure} /images/jupyterlab_console.png
---
name: fig-jl-console
alt: A window with two sections. The section on the left lists files in a
  directory. The section on the right is a console with text that begins
  "Python 3.9.6" and goes on to provide further details about the versions of
  Python and IPython. At the bottom of the console there is an input box.
---
A Python console running in JupyterLab.
```

At the bottom of the console, the text box beginning with `[ ]:` is called the
**prompt**. The prompt is where you'll type Python expressions. Ask Python to
compute the sum $2 + 2$ by typing the code `2 + 2` in the prompt and then
pressing `Shift`-`Enter`. Your code and the result from Python should look like
this:

```{figure} /images/jupyterlab_console_sum.png
---
name: fig-jl-console-sum
alt: A window with two sections. The section on the left lists files in a
  directory. The section on the right is a Python console. The console shows "2
  + 2" as input and "4" as output.
---
A Python console running in JupyterLab, showing the sum of two numbers.
```

The Python console displays your code and the result on separate lines. Both
begin with the tag `[1]` to indicate that they are the first expression and
result. Python will increment the tag each time you run an expression. The tag
numbers will restart from 1 each time you open a new Python console.

Now try typing the code `3 - 1` in the prompt and pressing `Shift`-`Enter`:

```{figure} /images/jupyterlab_console_diff.png
---
name: fig-jl-console-diff
alt: A window with two sections. The section on the left lists files in a
  directory. The section on the right is a Python console. The console shows "3
  + 1" as input and "2" as output.
---
A Python console running in JupyterLab, showing the difference of two numbers.
```

The tag on the code and result is `[2]`, and once again the result is displayed
after the tag.


## Python Basics

Try out some other arithmetic in the Python console. Besides `+` for addition,
the other arithmetic operators are:

* `-` for subtraction
* `*` for multiplication
* `/` for division
* `%` for remainder division (modulo)
* `**` for exponentiation

You can combine these and use parentheses `( )` to make more complicated
expressions, just as you would when writing a mathematical expression. When
Python computes a result, it follows the standard order of operations:
parentheses, exponentiation, multiplication, division, addition, and finally
subtraction.

For example, to compute the area of a triangle, $\frac{1}{2}
(\textrm{base})(\textrm{height})$, with base 3 and height 4, you can write:

```{code-cell}
3 * 4 / 2
```

You can write Python expressions with any number of spaces (including none)
around the operators and Python will still compute the result.  Later on,
you'll learn about other kinds of expressions where the spacing does matter.

:::{tip}
Use spaces!

As with writing text, putting spaces in your code makes it easier for you and
others to read, so it's good to make it a habit. Put a single space on each
side of most operators, after commas, and after keywords.
:::


### Variables

Python and most other programming languages allow you to create named values
called **variables**. You can create a variable with the assignment operator
`=` by writing a name on the left-hand side and a value or expression on the
right hand side. For example, to save the estimated area of the triangle in a
variable called `area`, you can write:

```{code-cell}
area = 3 * 4 / 2
```

In Python, variable names can consist of any combination of letters and
underscores (`_`). Names can also include numbers, but can't start with a
number. Spaces, dots (`.`), and other symbols are not allowed in variable
names. So `geese`, `top50dogs` and `nine_lives` are valid variable names, but
`goose teeth`, `tropical.fish` and `9_lives` are not.

:::{note}
The official Python style guide, [PEP 8][pep8], recommends against using
capital letters in variable names even though Python allows it. Capital letters
are conventionally used for other kinds of names. Following the recommendation
will make your code easier for other Python programmers to understand.

[pep8]: https://pep8.org/
:::

The main reason to use variables is to temporarily save results from
expressions so that you can use them in other expressions. For instance, now
you can use the `area` variable anywhere you want the area of the triangle.

Notice that when you assign a result to a variable, Python doesn't
automatically display that result. If you want to see the result as well, you
have to enter the variable's name as a separate expression:

```{code-cell}
area
```

Another reason to use variables is to make an expression clearer and more
general. For instance, you might want to compute the area of several triangles
with different bases and heights. Then the expression `3 * 4 / 2` is too
specific. Instead, you can create variables `base` and `height`, then rewrite
the expression as `base * height / 2`. This makes the expression easier to
understand, because the reader does not have to intuit that `3` and `4` are the
base and height in the formula. Here's the new code to compute and display the
area of a triangle with base 3 and height 4:

```{code-cell}
base = 3
height = 4
area = base * height / 2
area
```

Now if you want to compute the area for a different triangle, all you have to
do is change `base` and `height` and run the code again (Python will not update
`area` until you do this). Writing code that's general enough to reuse across
multiple problems can be a big time-saver in the long run. Later on, you'll see
ways to make this code even easier to reuse.

:::{tip}
Try to choose descriptive variable names, so that you and your collaborators
can understand the meaning and purpose of each variable when reading the code.
:::


(strings)=
### Strings

Python treats anything inside single or double quotes as literal text rather
than as an expression to evaluate. In programming jargon, a piece of literal
text is called a **string**. You can use whichever kind of quotes you prefer,
but the quote at the beginning of the string must match the quote at the end. 

```{code-cell}
'Hi'
```

```{code-cell}
"Hello!"
```

Numbers and strings are not the same thing, so for example Python considers `1`
different from `"1"`. You can use the number `1` in mathematical expressions,
but not the string `"1"`.


(comparisons)=
### Comparisons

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


(calling-functions)=
### Calling Functions

Python can do a lot more than just arithmetic. Most of Python's features are
provided through **functions**, pieces of reusable code. You can think of a
function as a machine that takes some inputs and uses them to produce some
output. In programming jargon, the inputs to a function are called
**arguments**, the output is called the **return value**, and when you use a
function, you're **calling** the function.

To call a function, write its name followed by parentheses. Put any arguments
to the function inside the parentheses. For example, the function to round a
number to a specified decimal place is named `round`. So you can round the
number `8.153` to the nearest integer with this code:

```{code-cell}
round(8.153)
```

Many functions accept more than one argument. For instance, the `round`
function accepts two arguments: the number to round, and the number of decimal
places to keep. When you call a function with multiple arguments, separate the
arguments with commas. So to round `8.153` to 1 decimal place:

```{code-cell}
round(8.153, 1)
```

When you call a function, Python assigns the arguments to the function's
**parameters**. Parameters are special variables that represent the inputs to a
function and only exist while that function runs. For example, the `round`
function has parameters `number` and `ndigits`. The next section,
{ref}`getting-help`, explains how to look up the parameters for a function.

Some parameters have **default arguments**. A parameter is automatically
assigned its default argument whenever the parameter's argument is not
specified explicitly. As a result, assigning arguments to these parameters is
optional. For instance, the `ndigits` parameter of `round` has a default
argument (round to the nearest integer), so it is okay to call `round` without
setting `ndigits`, as in `round(8.153)`. In contrast, the `numbers` parameter
does not have a default argument. {ref}`getting-help` explains how to look up
the default arguments for a function.

Python normally assigns arguments to parameters based on their position. The
first argument is assigned to the function's first parameter, the second to the
second, and so on. So in the code above, `8.153` is assigned to `number` and
`1` is assigned to `ndigits`.

You can make Python assign arguments to parameters by name with `=`, overriding
their positions. So some other ways you can write the call above are:

```{code-cell}
round(8.153, ndigits = 1)
```

```{code-cell}
round(number = 8.153, ndigits = 1)
```

```{code-cell}
round(ndigits = 1, number = 8.153)
```

All of these are equivalent. When you write code, choose whatever seems the
clearest to you. Leaving parameter names out of calls saves typing, but
including some or all of them can make the code easier to understand.

Parameters are not regular variables, and only exist while their associated
function runs. You can't set them before a call, nor can you access them after
a call. So this code causes an error:

```{code-cell}
:tags: [raises-exception]
number = 4.755
round(ndigits = 2)
```

In the error message, Python says that you forgot to assign an argument to the
parameter `number`. You can keep the variable `number` and correct the call by
making `number` an argument (for the parameter `number`):

```{code-cell}
round(number, ndigits = 2)
```

:::{note}
It might be surprising that Python's `round` function rounds 4.755 to 4.75
instead of 4.76, but it's [not a bug][py-round]. Most rounding functions are
slightly inaccurate because of how computers represent decimal numbers.

[py-round]: https://docs.python.org/3/library/functions.html#round

NumPy provides its own rounding function, `np.round`, which uses a different,
faster rounding algorithm and may give different results.
:::

Or, written more explicitly:

```{code-cell}
round(number = number, ndigits = 2)
```

The point is that variables and parameters are distinct, even if they happen to
have the same name. The variable `number` is not the same thing as the
parameter `number`.


(objects-attributes)=
### Objects & Attributes

Python represents data as **objects**. Numbers, strings, data structures, and
functions are all examples of objects.

An **attribute** is an object attached to another object. An attribute usually
contains metadata about the object to which it is attached. You can access
attributes by typing a `.` after an object.

When an attribute is a function, it's called a **method**. For example, all
strings have a `capitalize` method.  Here's the code to capitalize a string:

```{code-cell}
"snakes everywhere!".capitalize()
```

The built-in `dir` function lists all of the attributes attached to
an object. Here are the attributes for a string:

```{code-cell}
dir("hi")
```

:::{caution}
Attributes that begin with two underscores `__` are used by Python internally
and are usually not intended to be accessed directly.
:::


(sec-comments)=
### Comments

Like most programming languages, Python provides a way to mark parts of your
code as **comments**: expressions to ignore rather than run. Use comments to
plan, explain, and document your code. You can also temporarily comment out
code to prevent it from running, which can be helpful for testing and
debugging.

In Python, comments begin with number sign `#` and extend to the end of the
line:

```{code-cell}
# This is a comment.
```

Python will ignore comments when you run your code.


% :::{tip}
% For formal documentation, Python uses [docstrings][].
% 
% [docstrings]: https://peps.python.org/pep-0257/
% :::


(getting-help)=
## Getting Help

Learning and using a language is hard, so it's important to know how to get
help. The first place to look for help is Python's built-in documentation. In
the console, you can access the help pages with the `help` function.

There are help pages for all of Python's built-in functions, usually with the
same name as the function itself. So the code to open the help page for the
`round` function is:

```{code-cell}
:tags: [output_scroll]
help(round)
```

For functions, help pages usually include a brief description and a list of
parameters and default arguments. For instance, the help page for `round` shows
that there are two parameters `number` and `ndigits`. It also says that
`ndigits=None`, meaning the default argument for `ndigits` is the special
`None` value (you'll learn more about `None` in {ref}`sec-special-values`).

There are also help pages for other topics, such as built-in operators and
modules (you'll learn about modules in {ref}`sec-saving-loading-code`). To look
up the help page for an operator, put the operator's name in single or double
quotes. For example, this code opens the help page for the arithmetic
operators:

```{code-cell}
:tags: [output_scroll]
help("+")
```

It's always okay to put quotes around the name of the page when you use `help`,
but they're only required if the name contains non-alphabetic characters. So
`help(abs)`, `help('abs')`, and `help("abs")` all open the documentation for
`abs`, the absolute value function.

You can also browse the Python documentation [online][pydocs]. This is a good
way to explore the many different functions and data structures built into
Python.

[pydocs]: https://docs.python.org/3/

:::{important}
If you do use the online documentation, make sure to use the documentation for
the same version of Python as the one you have. Python displays the version
each time you open a new console, and the online documentation shows the
version in the upper left corner.
:::

Sometimes you might not know the name of the help page you want to look up. In
that case it's best to use an online search engine. When you search for help
with Python online, include "Python" as a search term.


### When Something Goes Wrong

As a programmer, sooner or later you'll run some code and get an error message
or result you didn't expect. Don't panic! Even experienced programmers make
mistakes regularly, so learning how to diagnose and fix problems is vital.

Try going through these steps:

1. If Python printed a warning or error message, read it! If you're not sure
   what the message means, try searching for it online.
2. Check your code for typographical errors, including incorrect
   capitalization, whitespace, and missing or extra commas, quotes, and
   parentheses.
3. Test your code one line at a time, starting from the beginning. After each
   line that assigns a variable, check that the value of the variable is what
   you expect. Try to determine the exact line where the problem originates
   (which may differ from the line that emits an error!).

If none of these steps help, try asking online. [Stack Overflow][stacko] is a
popular question and answer website for programmers. Before posting, make sure
to read about [how to ask a good question][goodq].

[stacko]: https://stackoverflow.com/
[goodq]: https://stackoverflow.com/help/how-to-ask


## Exercises

### Exercise

In a string, an **escape sequence** or **escape code** consists of a backslash
`\` followed by one or more characters. Escape characters make it possible to:

* Write quotes or backslashes in a string
* Use spaces in file paths
* Write characters that don't appear on your keyboard (for example characters
  in a different script system)

For example, the escape sequence `\n` means "newline character." A full list of
these sequences is available at [W3Schools][w3].

[w3]: https://www.w3schools.com/python/gloss_python_escape_characters.asp

1. Assign a string that contains a newline to the variable `newline`. Then
   display `newline` via the Python console.
2. The `print` function renders output in a properly formatted manner. Use this
   function to print `newline`.
3. How does the output between these two displays differ? Why do you think this
   is?
