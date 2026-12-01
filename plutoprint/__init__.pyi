from __future__ import annotations
from typing import Any, Union, Optional, BinaryIO, Iterator, Tuple, TypeVar
import os

__version__: str = ...
"""
Represents the PlutoPrint version string in the format 'major.minor.micro'.
"""

__version_info__: Tuple[int, int, int] = ...
"""
Represents the PlutoPrint version as a tuple of three integers: (major, minor, micro).
"""

__build_info__: str = ...
"""
Represents the PlutoPrint build information, including build date, platform, and compiler details.
"""

PLUTOBOOK_VERSION: int = ...
"""
Represents the compile-time PlutoBook version encoded as a single integer (major * 10000 + minor * 100 + micro).
"""

PLUTOBOOK_VERSION_MAJOR: int = ...
"""
Represents the compile-time major version number of PlutoBook.
"""

PLUTOBOOK_VERSION_MINOR: int = ...
"""
Represents the compile-time minor version number of PlutoBook.
"""

PLUTOBOOK_VERSION_MICRO: int = ...
"""
Represents the compile-time micro version number of PlutoBook.
"""

PLUTOBOOK_VERSION_STRING: str = ...
"""
Represents the compile-time PlutoBook version string in the format 'major.minor.micro'.
"""

def plutobook_version() -> int:
    """
    Returns the run-time PlutoBook version encoded as a single integer (major * 10000 + minor * 100 + micro).
    """

def plutobook_version_string() -> str:
    """
    Returns the run-time PlutoBook version as a string in the format 'major.minor.micro'.
    """

def plutobook_build_info() -> str:
    """
    Returns the PlutoBook build information, including build date, platform, and compiler details.
    """

def plutobook_set_fontconfig_path(path: Union[str, bytes, os.PathLike], /) -> None:
    """
    Set the `FONTCONFIG_PATH` environment variable for PlutoBook.

    This tells Fontconfig which directory to use for its configuration files.
    It must be called before creating any `Book` instance to ensure the
    specified configuration path is used.

    PlutoPrint calls this function on import with a default path made from
    the existing `FONTCONFIG_PATH`, `/etc/fonts` on Linux, and the bundled
    configuration. Calling it again replaces that default.

    :param path: Directory containing Fontconfig configuration files.
        Multiple directories can be separated with :data:`os.pathsep`.
    """

UNITS_PT: float = ...
"""
Represents the conversion factor for points (pt).
"""

UNITS_PC: float = ...
"""
Represents the conversion factor for picas (12 pt).
"""

UNITS_IN: float = ...
"""
Represents the conversion factor for inches (72 pt).
"""

UNITS_CM: float = ...
"""
Represents the conversion factor for centimeters (72 / 2.54 pt).
"""

UNITS_MM: float = ...
"""
Represents the conversion factor for millimeters (72 / 25.4 pt).
"""

UNITS_PX: float = ...
"""
Represents the conversion factor for CSS pixels (72 / 96 pt).
"""

class PageSize:
    """
    The `PageSize` class represents the dimensions of a page in points (1 / 72 inch).

    A `PageSize` is immutable. It can be unpacked as ``width, height = size``,
    compared with ``==`` and ``!=``, and passed to :func:`len`, which returns 2.
    """

    def __init__(self, width: float = 0.0, height: float = 0.0, /) -> None:
        """
        Initializes a new instance of the `PageSize` class.

        If only `width` is given, the height is set to the same value.

        :param width: The width of the page in points.
        :param height: The height of the page in points.
        """

    def __getitem__(self, index: int, /) -> float:
        """
        Allows access to the dimensions of the page using an index.

        Negative indices count from the end, so ``size[-1]`` is the height.

        :param index: The index to access (0 for width, 1 for height).
        :returns: The width if `index` is 0, the height if `index` is 1.
        :raises IndexError: If the index is out of range.
        """

    def __len__(self) -> int:
        """
        Returns the number of dimensions, which is always 2.
        """

    def __iter__(self) -> Iterator[float]:
        """
        Iterates over the width and the height, in that order.
        """

    def landscape(self) -> PageSize:
        """
        Returns a `PageSize` instance with width and height swapped if the current orientation is portrait (width < height).

        :returns: A `PageSize` instance with swapped dimensions if in portrait mode, otherwise the original dimensions.
        """

    def portrait(self) -> PageSize:
        """
        Returns a `PageSize` instance with width and height swapped if the current orientation is landscape (width > height).

        :returns: A `PageSize` instance with swapped dimensions if in landscape mode, otherwise the original dimensions.
        """

    @property
    def width(self) -> float:
        """
        The width of the page in points (1 / 72 inch).
        """

    @property
    def height(self) -> float:
        """
        The height of the page in points (1 / 72 inch).
        """

PAGE_SIZE_NONE: PageSize = ...
"""
Represents a page size with zero width and height.

A :class:`Book` with this size produces no pages unless the document sets one
with the CSS ``@page`` ``size`` property.
"""

PAGE_SIZE_LETTER: PageSize = ...
"""
Represents the Letter page size (8.5 x 11 inches).
"""

PAGE_SIZE_LEGAL: PageSize = ...
"""
Represents the Legal page size (8.5 x 14 inches).
"""

PAGE_SIZE_LEDGER: PageSize = ...
"""
Represents the Ledger page size (11 x 17 inches), also known as Tabloid.
"""

PAGE_SIZE_A3: PageSize = ...
"""
Represents the A3 page size (297 x 420 mm).
"""

PAGE_SIZE_A4: PageSize = ...
"""
Represents the A4 page size (210 x 297 mm).
"""

PAGE_SIZE_A5: PageSize = ...
"""
Represents the A5 page size (148 x 210 mm).
"""

PAGE_SIZE_B4: PageSize = ...
"""
Represents the B4 page size (250 x 353 mm).
"""

PAGE_SIZE_B5: PageSize = ...
"""
Represents the B5 page size (176 x 250 mm).
"""

class PageMargins:
    """
    The `PageMargins` class represents the margins of a page in points (1 / 72 inch).

    A `PageMargins` is immutable. It can be unpacked as ``top, right, bottom, left = margins``,
    compared with ``==`` and ``!=``, and passed to :func:`len`, which returns 4.
    """

    def __init__(self, top: float = 0.0, right: float = 0.0, bottom: float = 0.0, left: float = 0.0, /) -> None:
        """
        Initializes a new instance of the `PageMargins` class.

        Missing values are filled in like the CSS ``margin`` shorthand:

        - ``PageMargins(a)``: all four margins are ``a``.
        - ``PageMargins(a, b)``: top and bottom are ``a``, right and left are ``b``.
        - ``PageMargins(a, b, c)``: top is ``a``, right and left are ``b``, bottom is ``c``.
        - ``PageMargins(a, b, c, d)``: top, right, bottom and left, in that order.

        With no arguments, all margins are 0.

        :param top: The top margin of the page in points.
        :param right: The right margin of the page in points.
        :param bottom: The bottom margin of the page in points.
        :param left: The left margin of the page in points.
        """

    def __getitem__(self, index: int, /) -> float:
        """
        Allows access to the margins of the page using an index.

        Negative indices count from the end, so ``margins[-1]`` is the left margin.

        :param index: The index to access (0 for top, 1 for right, 2 for bottom, 3 for left).
        :returns: The top if `index` is 0, the right if `index` is 1, the bottom if `index` is 2, the left if `index` is 3.
        :raises IndexError: If the index is out of range.
        """

    def __len__(self) -> int:
        """
        Returns the number of margins, which is always 4.
        """

    def __iter__(self) -> Iterator[float]:
        """
        Iterates over the top, right, bottom and left margins, in that order.
        """

    @property
    def top(self) -> float:
        """
        The top margin of the page in points (1 / 72 inch).
        """

    @property
    def right(self) -> float:
        """
        The right margin of the page in points (1 / 72 inch).
        """

    @property
    def bottom(self) -> float:
        """
        The bottom margin of the page in points (1 / 72 inch).
        """

    @property
    def left(self) -> float:
        """
        The left margin of the page in points (1 / 72 inch).
        """

PAGE_MARGINS_NONE: PageMargins = ...
"""
Represents page margins of 0 points on all sides.
"""

PAGE_MARGINS_NORMAL: PageMargins = ...
"""
Represents normal page margins (72 points or 1 inch on all sides).
This is the default for :class:`Book`.

- Top: 72 points (1 inch)
- Right: 72 points (1 inch)
- Bottom: 72 points (1 inch)
- Left: 72 points (1 inch)
"""

PAGE_MARGINS_NARROW: PageMargins = ...
"""
Represents narrow page margins (36 points or 0.5 inches on all sides).

- Top: 36 points (0.5 inches)
- Right: 36 points (0.5 inches)
- Bottom: 36 points (0.5 inches)
- Left: 36 points (0.5 inches)
"""

PAGE_MARGINS_MODERATE: PageMargins = ...
"""
Represents moderate page margins.

- Top: 72 points (1 inch)
- Right: 54 points (0.75 inches)
- Bottom: 72 points (1 inch)
- Left: 54 points (0.75 inches)
"""

PAGE_MARGINS_WIDE: PageMargins = ...
"""
Represents wide page margins.

- Top: 72 points (1 inch)
- Right: 144 points (2 inches)
- Bottom: 72 points (1 inch)
- Left: 144 points (2 inches)
"""

class MediaType:
    """
    An enumeration class representing different media types.

    The media type decides which CSS ``@media`` rules apply. Use the ``MEDIA_TYPE_*`` constants.
    This class cannot be instantiated.
    """

MEDIA_TYPE_PRINT: MediaType = ...
"""
Represents the print media type.

CSS ``@media print`` rules apply. This is the default for :class:`Book`.
"""

MEDIA_TYPE_SCREEN: MediaType = ...
"""
Represents the screen media type.

CSS ``@media screen`` rules apply, so the output follows the document's screen styles.
"""

class PDFMetadata:
    """
    An enumeration class representing different types of metadata for PDF documents.

    Use the ``PDF_METADATA_*`` constants with :meth:`Book.set_metadata`, :meth:`Book.get_metadata`
    and :meth:`PDFCanvas.set_metadata`. This class cannot be instantiated.
    """

PDF_METADATA_TITLE: PDFMetadata = ...
"""
Represents the title metadata of a PDF document.
"""

PDF_METADATA_AUTHOR: PDFMetadata = ...
"""
Represents the author metadata of a PDF document.
"""

PDF_METADATA_SUBJECT: PDFMetadata = ...
"""
Represents the subject metadata of a PDF document.
"""

PDF_METADATA_KEYWORDS: PDFMetadata = ...
"""
Represents the keywords metadata of a PDF document.
"""

PDF_METADATA_CREATOR: PDFMetadata = ...
"""
Represents the creator metadata of a PDF document.
"""

PDF_METADATA_CREATION_DATE: PDFMetadata = ...
"""
Represents the creation date metadata of a PDF document.

The value must be in ISO 8601 format, YYYY-MM-DDThh:mm:ss, optionally followed by a time zone
(``Z``, ``+hh:mm`` or ``-hh:mm``), for example ``2026-12-01T10:00:00+01:00``.
If it is not set, the time the PDF is written is used.
"""

PDF_METADATA_MODIFICATION_DATE: PDFMetadata = ...
"""
Represents the modification date metadata of a PDF document.

The value uses the same format as :data:`PDF_METADATA_CREATION_DATE`.
If it is not set, the PDF has no modification date.
"""

class ImageFormat:
    """
    An enumeration class representing different image formats.

    Each format describes how an :class:`ImageCanvas` stores pixels in memory. These are not
    file formats. Use the ``IMAGE_FORMAT_*`` constants.
    This class cannot be instantiated.
    """

IMAGE_FORMAT_INVALID: ImageFormat = ...
"""
Represents an invalid image format.

Creating an :class:`ImageCanvas` with it raises :class:`Error`.
"""

IMAGE_FORMAT_ARGB32: ImageFormat = ...
"""
Represents the ARGB32 image format.

Each pixel is a 32-bit quantity, with alpha in the upper 8 bits, then red, then green, then blue.
The 32-bit quantities are stored native-endian.
Pre-multiplied alpha is used. (That is, 50% transparent red is 0x80800000, not 0x80ff0000.)
This is the default for :class:`ImageCanvas`.
"""

IMAGE_FORMAT_RGB24: ImageFormat = ...
"""
Represents the RGB24 image format.

Each pixel is a 32-bit quantity, with the upper 8 bits unused.
Red, Green, and Blue are stored in the remaining 24 bits in that order.
"""

IMAGE_FORMAT_A8: ImageFormat = ...
"""
Represents the A8 image format.

Each pixel is an 8-bit quantity holding an alpha value.
"""

IMAGE_FORMAT_A1: ImageFormat = ...
"""
Represents the A1 image format.

Each pixel is a 1-bit quantity holding an alpha value.
Pixels are packed together into 32-bit quantities.
The ordering of the bits matches the endianness of the platform.
On a big-endian machine, the first pixel is in the uppermost bit,
on a little-endian machine the first pixel is in the least-significant bit.
"""

class Error(Exception):
    """
    This exception is raised when a PlutoBook operation fails.

    For example, it is raised when a document cannot be loaded, an output file cannot be
    written, or a canvas cannot be created. The message describes the failure. Invalid
    arguments raise the usual built-in exceptions instead, such as :exc:`TypeError`,
    :exc:`ValueError` or :exc:`IndexError`.

    Example::

        import plutoprint

        book = plutoprint.Book()
        try:
            book.load_url("missing.html")
        except plutoprint.Error as error:
            print(error)  # Unable to open file '/path/to/missing.html': No such file or directory
    """

AnyCanvas = TypeVar('AnyCanvas', bound='Canvas')
"""
A type variable that represents any subclass of :class:`Canvas`.
"""

class Canvas:
    """
    An abstract base class that provides an interface for drawing graphics on a canvas.

    `Canvas` cannot be instantiated. Use :class:`ImageCanvas` to render to pixels in memory,
    or :class:`PDFCanvas` to render to a PDF file, and draw on it with :meth:`Book.render_page`
    or :meth:`Book.render_document`.

    A new canvas draws in its own units: pixels for an :class:`ImageCanvas` and points for a
    :class:`PDFCanvas`. The transformation methods change the units and origin used by
    later drawing.

    A canvas is a context manager that calls :meth:`finish` on exit.

    Example::

        import plutoprint

        book = plutoprint.Book()
        book.load_html("<h1>Hello</h1>")

        with plutoprint.PDFCanvas("hello.pdf", book.get_page_size()) as canvas:
            canvas.scale(plutoprint.UNITS_PX, plutoprint.UNITS_PX)
            book.render_page(canvas, 0)
    """

    def __enter__(self: AnyCanvas) -> AnyCanvas:
        """
        Enters a runtime context related to this object. Used to support the context management protocol.

        :returns: The canvas instance.
        """

    def __exit__(self, *exc_info: Any) -> None:
        """
        Exits the runtime context related to this object. Used to support the context management protocol.

        Calls :meth:`finish`. Exceptions raised inside the ``with`` block are not suppressed.

        :param exc_info: Exception information.
        """

    def flush(self) -> None:
        """
        Flushes any pending drawing operations.

        Call it before reading the pixels of an :class:`ImageCanvas` with :meth:`ImageCanvas.get_data`.
        """

    def finish(self) -> None:
        """
        Finishes all drawing operations and cleans up the canvas.

        For a :class:`PDFCanvas`, this completes and writes the PDF document. After this call,
        drawing on the canvas has no effect.
        """

    def translate(self, tx: float, ty: float, /) -> None:
        """
        Moves the canvas and its origin to a different point.

        The offsets are in the current units of the canvas.

        :param tx: The translation offset in the x-direction.
        :param ty: The translation offset in the y-direction.
        """

    def scale(self, sx: float, sy: float, /) -> None:
        """
        Scales the canvas units by the specified factors.

        :param sx: The scaling factor in the x-direction.
        :param sy: The scaling factor in the y-direction.
        """

    def rotate(self, angle: float, /) -> None:
        """
        Rotates the canvas around the current origin.

        A positive angle rotates clockwise on the page, since the y-axis points down.

        :param angle: The rotation angle in radians.
        """

    def transform(self, a: float, b: float, c: float, d: float, e: float, f: float, /) -> None:
        """
        Multiplies the current transformation matrix with the specified matrix.

        The matrix maps a point ``(x, y)`` to ``(a * x + c * y + e, b * x + d * y + f)``,
        like the CSS ``matrix()`` function.

        :param a: The horizontal scaling factor.
        :param b: The vertical skewing factor.
        :param c: The horizontal skewing factor.
        :param d: The vertical scaling factor.
        :param e: The horizontal translation offset.
        :param f: The vertical translation offset.
        """

    def set_matrix(self, a: float, b: float, c: float, d: float, e: float, f: float, /) -> None:
        """
        Resets the transformation matrix to the specified matrix.

        This replaces any earlier translation, scaling or rotation. The values are the same as
        in :meth:`transform`.

        :param a: The horizontal scaling factor.
        :param b: The vertical skewing factor.
        :param c: The horizontal skewing factor.
        :param d: The vertical scaling factor.
        :param e: The horizontal translation offset.
        :param f: The vertical translation offset.
        """

    def reset_matrix(self) -> None:
        """
        Resets the current transformation to the identity matrix.

        The canvas then draws in its own units again, with the origin at the top-left corner.
        """

    def clip_rect(self, x: float, y: float, width: float, height: float, /) -> None:
        """
        Intersects the current clip with the specified rectangle.

        Later drawing only affects the area inside the clip. The rectangle is in the current
        units of the canvas. Use :meth:`save_state` and :meth:`restore_state` to remove the clip
        again.

        :param x: The x-coordinate of the top-left corner of the rectangle.
        :param y: The y-coordinate of the top-left corner of the rectangle.
        :param width: The width of the rectangle.
        :param height: The height of the rectangle.
        """

    def clear_surface(self, red: float, green: float, blue: float, alpha: float = 1.0, /) -> None:
        """
        Clears the canvas surface with the specified color.

        The color replaces what is on the canvas instead of being blended with it. Only the area
        inside the current clip is cleared. Each component ranges from 0 to 1.

        :param red: The red component of the color.
        :param green: The green component of the color.
        :param blue: The blue component of the color.
        :param alpha: The alpha component of the color.
        """

    def save_state(self) -> None:
        """
        Saves the current state of the canvas.

        The state includes the transformation matrix and the clip. Each call must be matched
        by a later call to :meth:`restore_state`.
        """

    def restore_state(self) -> None:
        """
        Restores the most recently saved state of the canvas.

        Calling it without a matching :meth:`save_state` puts the canvas in an error state,
        and later drawing has no effect.
        """

class ImageCanvas(Canvas):
    """
    The `ImageCanvas` class provides an interface for rendering to memory buffers.

    A canvas created with the constructor starts fully transparent. Its units are pixels, with
    the origin at the top-left corner.

    Example::

        import math
        import plutoprint

        book = plutoprint.Book(media=plutoprint.MEDIA_TYPE_SCREEN)
        book.load_html("<h1>Hello</h1>")

        width = math.ceil(book.get_document_width())
        height = math.ceil(book.get_document_height())

        with plutoprint.ImageCanvas(width, height) as canvas:
            canvas.clear_surface(1, 1, 1)
            book.render_document(canvas)
            canvas.write_to_png("hello.png")
    """

    def __init__(self, width: int, height: int, format: ImageFormat = IMAGE_FORMAT_ARGB32, /) -> None:
        """
        Initializes a new `ImageCanvas` with the specified width, height, and format.

        The canvas allocates its own pixel buffer.

        :param width: The width of the canvas in pixels.
        :param height: The height of the canvas in pixels.
        :param format: The pixel format of the canvas.
        :raises Error: If the canvas cannot be created, for example because a size is negative or too large.
        """

    @classmethod
    def create_for_data(cls, data: memoryview, width: int, height: int, stride: int, format: ImageFormat = IMAGE_FORMAT_ARGB32, /) -> ImageCanvas:
        """
        Creates a new `ImageCanvas` for the given writable data buffer.

        The canvas draws directly into `data`, which can be any writable object that supports
        the buffer protocol, such as a :class:`bytearray`, a :class:`memoryview` or a NumPy array.
        The canvas keeps the buffer in use for as long as the canvas exists.

        The stride must be a multiple of 4 and at least the number of bytes one row needs in
        the given format, for example ``4 * width`` for :data:`IMAGE_FORMAT_ARGB32`. The buffer
        must hold at least ``height * stride`` bytes.

        :param data: A writable buffer holding the image data.
        :param width: The width of the canvas in pixels.
        :param height: The height of the canvas in pixels.
        :param stride: The stride (number of bytes per row) of the image data.
        :param format: The pixel format of the canvas.
        :returns: A new instance of `ImageCanvas`.
        :raises BufferError: If `data` is not writable.
        :raises ValueError: If `width`, `height` or `stride` is negative, or `data` is too small.
        :raises Error: If the canvas cannot be created, for example because the stride is invalid.
        """

    def get_data(self) -> memoryview:
        """
        Returns a writable memoryview of the image data buffer.

        The view is one-dimensional, with one byte per item and ``height * stride`` bytes in
        total. The pixel layout depends on the format; see :class:`ImageFormat`. Call
        :meth:`flush` before reading the data after drawing.

        :returns: A writable memoryview of the image data.

        Example: converting an :data:`IMAGE_FORMAT_ARGB32` canvas to a Pillow image on a
        little-endian machine::

            from PIL import Image

            canvas.flush()
            image = Image.frombuffer("RGBA", (canvas.get_width(), canvas.get_height()),
                                     bytes(canvas.get_data()), "raw", "BGRa", canvas.get_stride())
        """

    def get_width(self) -> int:
        """
        Returns the width of the canvas.

        :returns: The width of the canvas in pixels.
        """

    def get_height(self) -> int:
        """
        Returns the height of the canvas.

        :returns: The height of the canvas in pixels.
        """

    def get_stride(self) -> int:
        """
        Returns the stride (number of bytes per row) of the image data.

        The stride can be larger than the bytes needed for the pixels of a row, because each
        row is padded to a multiple of 4 bytes.

        :returns: The stride of the image data.
        """

    def get_format(self) -> ImageFormat:
        """
        Returns the pixel format of the canvas.

        :returns: The pixel format of the canvas.
        """

    def write_to_png(self, filename: Union[str, bytes, os.PathLike], /) -> None:
        """
        Writes the image data to a file at the specified path as PNG.

        :param filename: The file path where the PNG should be written.
        :raises Error: If the file cannot be written or the canvas has been finished.
        """

    def write_to_png_stream(self, stream: BinaryIO, /) -> None:
        """
        Writes the image data to a writable binary stream as PNG.

        :param stream: A writable binary stream where the PNG data should be written.
        :raises TypeError: If `stream` has no ``write`` method.
        :raises Error: If the PNG cannot be written or the canvas has been finished.
        """

class PDFCanvas(Canvas):
    """
    The `PDFCanvas` class provides an interface for rendering to Adobe PDF files.

    The canvas units are points, with the origin at the top-left corner of the page. Draw a page,
    call :meth:`show_page` to start the next one, and call :meth:`finish`, or leave the ``with``
    block, to complete the document. The last page is added by :meth:`finish` if
    :meth:`show_page` was not called for it, and no empty page is added after a final
    :meth:`show_page`.

    Example::

        import plutoprint

        book = plutoprint.Book(plutoprint.PAGE_SIZE_A4)
        book.load_html("<h1>Hello</h1>")

        # Write the pages in reverse order
        with plutoprint.PDFCanvas("reversed.pdf", book.get_page_size()) as canvas:
            canvas.scale(plutoprint.UNITS_PX, plutoprint.UNITS_PX)
            for index in reversed(range(book.get_page_count())):
                canvas.set_size(book.get_page_size_at(index))
                book.render_page(canvas, index)
                canvas.show_page()
    """

    def __init__(self, filename: Union[str, bytes, os.PathLike], size: PageSize, /) -> None:
        """
        Initializes a new `PDFCanvas` with the specified file path and page size.

        The file is created right away and the document is written to it when the canvas is
        finished.

        :param filename: The file path where the PDF document will be written.
        :param size: The size of the PDF page.
        :raises Error: If the file cannot be created.
        """

    @classmethod
    def create_for_stream(cls, stream: BinaryIO, size: PageSize, /) -> PDFCanvas:
        """
        Creates a new `PDFCanvas` for the given writable binary stream and page size.

        The canvas calls the stream's ``write`` method with :class:`bytes` while it renders and
        when it is finished. If ``write`` raises an exception, the exception is printed and the
        rest of the output is lost.

        :param stream: A writable binary stream where the PDF document will be written.
        :param size: The size of the PDF page.
        :returns: A new instance of `PDFCanvas`.
        :raises TypeError: If `stream` has no ``write`` method.
        """

    def set_metadata(self, metadata: PDFMetadata, value: str, /) -> None:
        """
        Sets the metadata of the PDF document.

        The :data:`PDF_METADATA_CREATION_DATE` and :data:`PDF_METADATA_MODIFICATION_DATE` values must be in ISO-8601 format: YYYY-MM-DDThh:mm:ss.
        An optional timezone of the form "[+/-]hh:mm" or "Z" for UTC time can be appended. All other metadata values can be any string.

        If no creation date is set, the time the document is written is used.

        :param metadata: The type of metadata to set.
        :param value: The value of the metadata.
        """

    def set_size(self, size: PageSize, /) -> None:
        """
        Sets the size of the PDF page.

        This function should only be called before any drawing operations have been performed on the current page.
        The simplest way to do this is to call this function immediately after creating the canvas or immediately
        after completing a page with :meth:`show_page`.

        :param size: The size of the PDF page.
        """

    def show_page(self) -> None:
        """
        Emits the current page and starts a new page.

        The new page has the size set by the last call to :meth:`set_size`, or the size given
        when the canvas was created.
        """

class ResourceData:
    """
    This class represents a piece of fetched data (resource).

    A :class:`ResourceFetcher` returns one from :meth:`ResourceFetcher.fetch_url`. The MIME type
    tells PlutoBook how to read the content: for the document itself it chooses between HTML,
    XML and image, as in :meth:`Book.load_data`, and an SVG image needs ``image/svg+xml``.
    Other images are recognized from their content.

    PlutoBook currently reads all text as UTF-8. The text encoding is stored, but it is not
    used to decode the content yet.
    """

    def __init__(self, content: Union[str, bytes], mime_type: str = '', text_encoding: str = '') -> None:
        """
        Initializes a new instance of `ResourceData`.

        A :class:`str` is stored as UTF-8. Bytes-like content is not copied: the resource keeps
        the buffer in use and shares its memory, so do not change the buffer afterwards.

        :param content: The content of the resource, as text or a bytes-like object.
        :param mime_type: The MIME type of the resource, such as ``text/css``. Defaults to an empty string.
        :param text_encoding: The text encoding of the resource, such as ``utf-8``. Defaults to an empty string.
        """

    def get_content(self) -> memoryview:
        """
        Returns the content of the resource.

        :returns: A read-only memoryview of the content.
        """

    def get_mime_type(self) -> str:
        """
        Returns the MIME type of the resource.

        :returns: The MIME type of the resource.
        """

    def get_text_encoding(self) -> str:
        """
        Returns the text encoding of the resource.

        :returns: The text encoding of the resource.
        """

class ResourceFetcher:
    """
    Base class for fetching external resources.

    Subclass it and override :meth:`fetch_url` to control how a :class:`Book` loads the document
    and its resources, such as stylesheets, fonts and images. Assign an instance to
    :attr:`Book.custom_resource_fetcher` to use it.

    The fetcher receives absolute URLs: relative references are resolved first, and local paths
    become ``file://`` URLs. ``data:`` URLs are decoded by PlutoBook and never reach the fetcher.

    If :meth:`fetch_url` raises an exception or does not return a :class:`ResourceData`, the
    traceback is printed and the resource is not loaded. For the document itself, the load
    method then raises :class:`Error`. A missing stylesheet, font or image is skipped.

    Example::

        import plutoprint

        class MemoryFetcher(plutoprint.ResourceFetcher):
            def __init__(self, files):
                super().__init__()
                self.files = files

            def fetch_url(self, url):
                if url in self.files:
                    return plutoprint.ResourceData(self.files[url], "text/css", "utf-8")
                return super().fetch_url(url)

        book = plutoprint.Book()
        book.custom_resource_fetcher = MemoryFetcher({
            "https://example.com/style.css": "h1 { color: navy }",
        })
        book.load_html('<link rel="stylesheet" href="style.css"><h1>Hello</h1>',
                       base_url="https://example.com/")
    """

    def fetch_url(self, url: str, /) -> ResourceData:
        """
        Fetches a resource from the specified URL. This method can be overridden in derived classes.

        The base implementation fetches the URL the same way PlutoBook does by default, using the
        settings of :data:`default_resource_fetcher`. Call it from an override to fall back to the
        default behavior.

        :param url: The URL of the resource.
        :returns: The fetched resource data.
        :raises Error: If the base implementation cannot fetch the URL.
        """

class DefaultResourceFetcher(ResourceFetcher):
    """
    Default implementation of `ResourceFetcher`.

    It loads ``file://`` URLs from disk and, when PlutoBook is built with the ``curl`` feature
    (see :func:`plutobook_build_info`), fetches network URLs such as ``http://`` and ``https://``.
    HTTP error responses count as failures.

    This class cannot be instantiated. Use the single instance :data:`default_resource_fetcher`.
    Its settings apply to the whole process, including calls to :meth:`ResourceFetcher.fetch_url`
    from a custom fetcher.
    """

    def set_ssl_cainfo(self, path: Union[str, bytes, os.PathLike], /) -> None:
        """
        Sets the path to a file containing trusted CA certificates.

        If not set, PlutoBook uses the first CA bundle it finds in common system locations, such
        as ``/etc/ssl/certs/ca-certificates.crt``, unless it was built with its ``autodetect-ca``
        option disabled.

        :param path: Path to the CA certificate bundle file.
        """

    def set_ssl_capath(self, path: Union[str, bytes, os.PathLike], /) -> None:
        """
        Sets the path to a directory containing trusted CA certificates.

        If not set, PlutoBook uses ``/etc/ssl/certs`` if it exists, unless it was built with its
        ``autodetect-ca`` option disabled.

        :param path: Path to the directory with CA certificates.
        """

    def set_ssl_verify_peer(self, verify: bool, /) -> None:
        """
        Enables or disables SSL peer certificate verification.

        If not set, verification is enabled by default.

        :param verify: `True` to verify the peer, `False` to disable verification.
        """

    def set_ssl_verify_host(self, verify: bool, /) -> None:
        """
        Enables or disables SSL host name verification.

        If not set, verification is enabled by default.

        :param verify: `True` to verify the host, `False` to disable verification.
        """

    def set_http_follow_redirects(self, follow: bool, /) -> None:
        """
        Enables or disables automatic following of HTTP redirects.

        If not set, following redirects is enabled by default.

        :param follow: `True` to follow redirects, `False` to disable.
        """

    def set_http_max_redirects(self, amount: int, /) -> None:
        """
        Sets the maximum number of redirects to follow.

        If not set, the default maximum is `30`.

        :param amount: Maximum number of redirects.
        """

    def set_http_timeout(self, timeout: int, /) -> None:
        """
        Sets the maximum time allowed for an HTTP request.

        The timeout covers the whole request, including the download. If not set, the default
        timeout is `30` seconds.

        :param timeout: Timeout duration in seconds.
        """

default_resource_fetcher: DefaultResourceFetcher = ...
"""
Represents the default fetcher used to fetch external resources such as stylesheets, fonts, and images.

It is used by every :class:`Book` without a :attr:`Book.custom_resource_fetcher`.

Example::

    import plutoprint

    plutoprint.default_resource_fetcher.set_http_timeout(10)
    plutoprint.default_resource_fetcher.set_ssl_cainfo("/etc/myapp/ca-bundle.pem")
"""

MIN_PAGE_COUNT: int = ...
"""
Represents a sentinel value less than any valid page count.

It is the default `page_start` of :meth:`Book.write_to_pdf`, so writing starts at the first page.
"""

MAX_PAGE_COUNT: int = ...
"""
Represents a sentinel value greater than any valid page count.

It is the default `page_end` of :meth:`Book.write_to_pdf`, so writing ends at the last page.
"""

class Book:
    """
    The `Book` class loads an HTML or XML document, lays it out in pages, and writes it as PDF or PNG.

    Page sizes and margins are in points. Viewport and document sizes, and the area passed to
    :meth:`render_document`, are in CSS pixels (1 / 96 inch).

    Example::

        import plutoprint

        book = plutoprint.Book(plutoprint.PAGE_SIZE_A4, plutoprint.PAGE_MARGINS_NARROW)
        book.load_html("<h1>Hello</h1>", user_style="h1 { color: navy }")
        book.set_metadata(plutoprint.PDF_METADATA_TITLE, "Hello")
        book.write_to_pdf("hello.pdf")
    """

    def __init__(self, size: PageSize = PAGE_SIZE_A4, margins: PageMargins = PAGE_MARGINS_NORMAL, media: MediaType = MEDIA_TYPE_PRINT) -> None:
        """
        Initializes a new `Book` instance with the specified page size, margins, and media type.

        The document can still change the size and margins of its pages with CSS ``@page`` rules.

        :param size: The initial page size.
        :param margins: The initial page margins.
        :param media: The media type used for media queries.
        """

    def get_viewport_width(self) -> float:
        """
        Returns the width of the viewport.

        The viewport is the initial page size minus the initial margins. It is the size that
        media queries and viewport units such as ``vw`` refer to.

        :returns: The width of the viewport in pixels.
        """

    def get_viewport_height(self) -> float:
        """
        Returns the height of the viewport.

        :returns: The height of the viewport in pixels.
        """

    def get_document_width(self) -> float:
        """
        Returns the width of the document.

        This is the size of the laid-out document as one continuous area, the size that
        :meth:`render_document` and :meth:`write_to_png` use. It is 0 when no document is loaded.

        :returns: The width of the document in pixels.
        """

    def get_document_height(self) -> float:
        """
        Returns the height of the document.

        See :meth:`get_document_width`. It is 0 when no document is loaded.

        :returns: The height of the document in pixels.
        """

    def get_page_count(self) -> int:
        """
        Returns the number of pages in the document.

        It is 0 when no document is loaded.

        :returns: The number of pages.
        """

    def get_page_size(self) -> PageSize:
        """
        Returns the initial page size.

        This is the size given to the constructor. Use :meth:`get_page_size_at` for the size of
        an actual page, which CSS ``@page`` rules can change.

        :returns: The initial page size.
        """

    def get_page_size_at(self, page_index: int, /) -> PageSize:
        """
        Returns the size of the page at the specified index.

        :param page_index: The index of the page, starting at 0.
        :returns: The size of the specified page.
        :raises IndexError: If the index is not less than :meth:`get_page_count`.
        """

    def get_page_margins(self) -> PageMargins:
        """
        Returns the initial page margins.

        :returns: The initial page margins.
        """

    def get_media_type(self) -> MediaType:
        """
        Returns the media type.

        :returns: The media type.
        """

    def set_metadata(self, metadata: PDFMetadata, value: str, /) -> None:
        """
        Sets the metadata of the PDF document.

        The :data:`PDF_METADATA_CREATION_DATE` and :data:`PDF_METADATA_MODIFICATION_DATE` values must be in ISO-8601 format: YYYY-MM-DDThh:mm:ss.
        An optional timezone of the form "[+/-]hh:mm" or "Z" for UTC time can be appended. All other metadata values can be any string.

        Set metadata after loading the document, because loading clears it.

        :param metadata: The type of metadata to set.
        :param value: The value of the metadata.
        """

    def get_metadata(self, metadata: PDFMetadata, /) -> Optional[str]:
        """
        Gets the value of the specified metadata.

        :param metadata: The type of metadata to get.
        :returns: The value of the specified metadata, or `None` if it is not set.
        """

    def load_url(self, url: str, user_style: str = '', user_script: str = '') -> None:
        """
        Loads the document from the specified URL.

        The URL can also be a local file path, which is resolved against the current directory.
        Relative URLs in the document are resolved against it.

        Loading replaces the current document and clears any metadata set with :meth:`set_metadata`.

        :param url: The URL to load the document from.
        :param user_style: An optional user-defined style to apply, as CSS text.
        :param user_script: Currently unused: PlutoBook does not run scripts yet, so this has no effect.
        """

    def load_data(self, data: Union[str, bytes], mime_type: str = '', text_encoding: str = '', user_style: str = '', user_script: str = '', base_url: str = '') -> None:
        """
        Loads the document from the specified data.

        The MIME type decides how the data is read: XML types such as ``application/xhtml+xml``
        and ``image/svg+xml`` are parsed as XML, supported image types are shown as an image, and
        anything else, including an empty MIME type, is parsed as HTML.

        Loading replaces the current document and clears any metadata set with :meth:`set_metadata`.

        :param data: The data to load the document from.
        :param mime_type: The MIME type of the data.
        :param text_encoding: The text encoding of the data. Currently unused: PlutoBook reads all text as UTF-8.
        :param user_style: An optional user-defined style to apply, as CSS text.
        :param user_script: Currently unused: PlutoBook does not run scripts yet, so this has no effect.
        :param base_url: The base URL for resolving relative URLs.
        """

    def load_image(self, data: Union[str, bytes], mime_type: str = '', text_encoding: str = '', user_style: str = '', user_script: str = '', base_url: str = '') -> None:
        """
        Loads the document from the specified image data.

        The image is shown in an otherwise empty HTML document. Supported types are
        ``image/png``, ``image/jpeg``, ``image/gif``, ``image/bmp`` and ``image/svg+xml``, and
        ``image/webp`` when PlutoBook is built with the ``webp`` feature.

        Loading replaces the current document and clears any metadata set with :meth:`set_metadata`.

        :param data: The image data to load the document from.
        :param mime_type: The MIME type of the data.
        :param text_encoding: The text encoding of the data. Currently unused: PlutoBook reads all text as UTF-8.
        :param user_style: An optional user-defined style to apply, as CSS text.
        :param user_script: Currently unused: PlutoBook does not run scripts yet, so this has no effect.
        :param base_url: The base URL for resolving relative URLs.
        """

    def load_xml(self, data: str, user_style: str = '', user_script: str = '', base_url: str = '') -> None:
        """
        Loads the document from the specified XML data.

        Loading replaces the current document and clears any metadata set with :meth:`set_metadata`.

        :param data: The XML data to load the document from.
        :param user_style: An optional user-defined style to apply, as CSS text.
        :param user_script: Currently unused: PlutoBook does not run scripts yet, so this has no effect.
        :param base_url: The base URL for resolving relative URLs.
        """

    def load_html(self, data: str, user_style: str = '', user_script: str = '', base_url: str = '') -> None:
        """
        Loads the document from the specified HTML data.

        Loading replaces the current document and clears any metadata set with :meth:`set_metadata`.

        :param data: The HTML data to load the document from.
        :param user_style: An optional user-defined style to apply, as CSS text.
        :param user_script: Currently unused: PlutoBook does not run scripts yet, so this has no effect.
        :param base_url: The base URL for resolving relative URLs.
        """

    def clear_content(self) -> None:
        """
        Clears the content of the document.

        This also clears any metadata set with :meth:`set_metadata`.
        """

    def render_page(self, canvas: Canvas, page_index: int, /) -> None:
        """
        Renders the specified page to the given canvas.

        The page is drawn in CSS pixels at the canvas origin. On a :class:`PDFCanvas`, scale the
        canvas by :data:`UNITS_PX` first so that the page fills a PDF page of the same size.

        :param canvas: The canvas to render the page on.
        :param page_index: The index of the page to render, starting at 0.
        :raises IndexError: If the index is not less than :meth:`get_page_count`.
        """

    def render_document(self, canvas: Canvas, rect: Tuple[float, float, float, float] = ..., /) -> None:
        """
        Renders the entire document to the given canvas.

        The document is drawn as one continuous area, without page breaks, in CSS pixels.

        :param canvas: The canvas to render the document on.
        :param rect: The area to render as ``(x, y, width, height)`` in CSS pixels.
            By default the whole document is rendered.
        """

    def write_to_pdf(self, filename: Union[str, bytes, os.PathLike], page_start: int = MIN_PAGE_COUNT, page_end: int = MAX_PAGE_COUNT, page_step: int = 1) -> None:
        """
        Writes the document to a file at the specified path as PDF.

        Pages are numbered from 1. `page_start` and `page_end` are clamped to the pages of the
        document, and a negative `page_step` writes the pages in reverse order, for example
        ``write_to_pdf("reversed.pdf", MAX_PAGE_COUNT, MIN_PAGE_COUNT, -1)``.

        :param filename: The file path where the PDF document will be written.
        :param page_start: The first page in the range to be written (inclusive).
        :param page_end: The last page in the range to be written (inclusive).
        :param page_step: The increment used to advance through pages in the range.
        :raises Error: If the range is invalid or the output cannot be written.
        """

    def write_to_pdf_stream(self, stream: BinaryIO, page_start: int = MIN_PAGE_COUNT, page_end: int = MAX_PAGE_COUNT, page_step: int = 1) -> None:
        """
        Writes the document to a writable binary stream as PDF.

        The page range works as in :meth:`write_to_pdf`.

        :param stream: The writable binary stream where the PDF document will be written.
        :param page_start: The first page in the range to be written (inclusive).
        :param page_end: The last page in the range to be written (inclusive).
        :param page_step: The increment used to advance through pages in the range.
        :raises Error: If the range is invalid or the output cannot be written.
        """

    def write_to_png(self, filename: Union[str, bytes, os.PathLike], width: int = -1, height: int = -1) -> None:
        """
        Writes the document to a file at the specified path as PNG.

        The whole document is drawn as one image, without page breaks. With neither size given,
        the image has the document size in CSS pixels. With one size given, the other keeps the
        document's aspect ratio. With both given, the document is stretched to fit.

        :param filename: The file path where the PNG image will be written.
        :param width: The desired width in pixels, or -1 to auto-scale based on the document size.
        :param height: The desired height in pixels, or -1 to auto-scale based on the document size.
        :raises Error: If no document is loaded or the image cannot be written.
        """

    def write_to_png_stream(self, stream: BinaryIO, width: int = -1, height: int = -1) -> None:
        """
        Writes the document to a writable binary stream as PNG.

        The image is sized as in :meth:`write_to_png`.

        :param stream: The writable binary stream where the PNG image will be written.
        :param width: The desired width in pixels, or -1 to auto-scale based on the document size.
        :param height: The desired height in pixels, or -1 to auto-scale based on the document size.
        :raises Error: If no document is loaded or the image cannot be written.
        """

    custom_resource_fetcher: Optional[ResourceFetcher] = None
    """
    Optional fetcher that overrides the default when fetching resources for this document.

    Set it before loading the document, since the document itself is fetched with it too.
    Assigning anything other than a :class:`ResourceFetcher` or `None` raises :exc:`TypeError`.
    """
