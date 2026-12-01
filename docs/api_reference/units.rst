Units
=====

.. currentmodule:: plutoprint

PlutoPrint measures page sizes and margins in points (pt). A point is 1/72 of an inch.
Each ``UNITS_*`` constant is the number of points in one unit: multiply a length by it to
convert the length to points, and divide points by it to convert back.

.. list-table::
   :header-rows: 1

   * - Constant
     - Unit
     - Points
   * - :data:`UNITS_PT`
     - point
     - 1
   * - :data:`UNITS_PC`
     - pica
     - 12
   * - :data:`UNITS_IN`
     - inch
     - 72
   * - :data:`UNITS_CM`
     - centimeter
     - 72 / 2.54 (about 28.35)
   * - :data:`UNITS_MM`
     - millimeter
     - 72 / 25.4 (about 2.835)
   * - :data:`UNITS_PX`
     - CSS pixel
     - 72 / 96 (0.75)

Page sizes and margins
----------------------

.. code-block:: python

   import plutoprint

   # A4 from millimeters, equal to plutoprint.PAGE_SIZE_A4
   size = plutoprint.PageSize(210 * plutoprint.UNITS_MM, 297 * plutoprint.UNITS_MM)

   # 2 cm margins on every side
   margins = plutoprint.PageMargins(2 * plutoprint.UNITS_CM)

   book = plutoprint.Book(size, margins)

   # Points back to inches: about 8.27
   width_in = book.get_page_size().width / plutoprint.UNITS_IN

CSS pixels
----------

:class:`Book` reports document and viewport sizes in CSS pixels. A CSS pixel is 1/96 of
an inch, so multiply by :data:`UNITS_PX` to get points:

.. code-block:: python

   book.load_html("<h1>Hello</h1>")

   width_pt = book.get_document_width() * plutoprint.UNITS_PX

A :class:`PDFCanvas` draws in points. Scale it by :data:`UNITS_PX` to draw a page in CSS
pixels:

.. code-block:: python

   with plutoprint.PDFCanvas("hello.pdf", book.get_page_size()) as canvas:
       canvas.scale(plutoprint.UNITS_PX, plutoprint.UNITS_PX)
       book.render_page(canvas, 0)

Constants
---------

.. autodata:: UNITS_PT

.. autodata:: UNITS_PC

.. autodata:: UNITS_IN

.. autodata:: UNITS_CM

.. autodata:: UNITS_MM

.. autodata:: UNITS_PX
