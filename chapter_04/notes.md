What is divide and conquer (D&C)?

Solving a problem by breaking a bigger problem down into smaller version of the same problem until a base case is reached.

What are the two steps involved in D&C?

Figuring out the base case and dividing the problem down until it reaches the base case.

What is the base case?

The base is the final case that allows us to break out of the recursive loop, like a final answer that we have to figure out.

What is the recursive case?

The case that divides the problem and makes it into smaller cases.

How does quicksort work?

Quicksort takes a random element in the array as a pivot and makes two smaller array, one for elements smaller than the pivot and one for elements bigger.
Quicksort is then called on to the two new temporary array until a base case is reached. The base case for quicksort is if the array length is less than 2
since an array with 0 element is sorted and an array with 1 element is also sorted.

Why does pivot selection matter?

With an inefficient pivot quicksort might have the run through the twice causing O(n^2) as its run time,
 but with a better pivot the run time would be O(n log n)

What's the difference between average and worst-case quicksort performance?
O(n^2) would be the worst-case  and O(n log n) would be the average also the best case.