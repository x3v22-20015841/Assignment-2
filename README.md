<h1><div align="center"> A Python Home Library Book Management System in Two Formats: Text-Based and Tkinter.</div align="center"></h1>

<h2>Section 1: Project Description</h2>

I designed and built a home library management system as a way to advance my family's existing book management system, which is a workbook of excel spreadsheets to track new books; where in the house each book is, or whether it is at university with myself or my siblings; when a book was last read and by whom; and which books we no longer have.

The Python book management system makes it easier to search for, add, update and remove books, while still keeping track of how recently books were read and by whom. The GUI format in particular, with its use of buttons and messageboxes, makes editing the inventory easier than an excel tracker.

This application was built in Python with both command line (text-based) and GUI formats to satisfy assessment criteria. I used Tkinter for the GUI format due to its ease of use as a built-in GUI library for Python and because it is the GUI library that I currently have the most experience of and familiarity with. The Pandas library has been particularly useful as a way to link a base version of our existing book inventory into the code and for reading and writing to the pre-existing list of books.

<h3><em>Challenges and Future Development:</em></h3>

One aspect that I've found particularly challenging during the development of this application came as I started to design and build the GUI format. Despite building the bases of the buttons for my functions, linking them properly back to the core code, the view function was displaying the table of books in the command line, rather than the master window. Looking back over my core and command line modules allowed me to find that the problem lay with how I had initially written my core logic and to redistribute the logic for the functions more accurately, to prevent the GUI code from being overwritten with text-based logic.

Another key challenge for this project has been the time constraints of the assignment. Using the existing book list as the inventory starting point has allowed for better demonstration of each function of the application in a shorter space of time. This has been particularly useful for demonstrating the view, search and update functions.

Some features that I'm hoping to implement in the future include adding functions to make recording for insurance purposes easier, such as logging publication details and initial and current retail values for all of the books in the inventory. I am planning to at some point reintroduce recording the owners of each book in our inventory, which will involve adding functionality to log, update and store this field of information. Likewise, a sort function to allow books in the same series, or written by the same author to be viewed alongside each other within the full table, even if they have been added to the inventory at different times is a feature that I am planning to add.

<h2>Section 2: Install and Run</h2>

Below is a guide to installing and running this application for the first time:

<ol>
    <li>Download the repo files - particularly the core, text-based and GUI module files.</li>
        <ol>
            <li>If you will be pairing the application with your own pre-existing inventory file, use the import_uuid file to generate IDs for all of your existing logged books, adjusting the range to your list's current length.<br>(N.B: Unlike the range parameter in basic Python, range here is inclusive of the number given.)</li>
        </ol>
    <li>Make sure that <strong>Pandas</strong> and <strong>openpyxl</strong> are installed to your device, using Python's <strong>pip install</strong> feature in your command line, so that Python can find them when importing the core module.</li>
    <li>Open the core_module file either in an IDE, code editor or to edit in Notepad and replace the existing file path with the file path to your verson of the inventory file, or your own inventory file.</li>
    <li>If you are going straight to running the application using the provided inventory file, open your command line and point it at the folder holding the downloaded repo files (e.g: Downloads) before running Python.</li>
        <ol>
            <li>To point the command line to a specific folder, use the command <strong>'cd'</strong>, followed by the name of the next folder along the file path, until you reach the relevant folder.</li>
            <li>Import the core_module file and give it the name of 'cm', then import whichever format you would prefer to run (cmd_ln_module or gui_base).</li>
            <li>To open the management system when using the text-based format, use the command <strong>'cmd_ln_module.main()'</strong>. The master window of the GUI format will open on importing the module.</li>
            <li>When the GUI master window opens, maximise the window to see all application functions.</li>
        </ol>
    <li>If you are pairing the application with your own excel file, make sure that the file has the corresponding column titles.</li>
        <ol>
            <li>Once this has been completed, follow step 4 and its substeps.</li>
        </ol>
</ol>

For every future use, always make sure that the command prompt is pointing at the right directory before initialising Python.

<h3><em>Screenshot examples from the instructions above:</em></h3>

![Screenshot example of directing the command line to a folder.](/Images//Screenshot-example-cd-path.png "Example cd directing") (See step 4.1.)

![Screenshot of naming standard for core module import.](/Images//Screenshot-import-core.png) (See step 4.2.)

![Screenshot of command to initialise the text-based format of the application.](/Images//Screenshot-initialise-text-app.png) (See step 4.3.)

<h2>Section 3: How To Use</h2>

![Screenshot of the main menu for the text-based format.](/Images//Screenshot_main.png "Screenshot of the main menu")

The text-based format, once loaded (See Section 2 for how to load this), takes its input initially in the form of the number corresponding to each option.<br>For example: '1' brings up all of the books in the inventory and '2' asks you, step by step, for details of the book you wish to add and assigns it a unique ID in the background.

Options 2 to 5 will accept alphabetical and numberical values.<br>However, Options 4 and 5 will specifically take only a valid ID string, including the dashes. Once a valid ID string has been inputted for option 4, it will then work the same way as option 2, allowing you to update the details for the selected book.

Option 3 will accept keywords that are included in one of the following columns:
    <ul>
        <li>Book ID</li>
        <li>Title</li>
        <li>Author</li>
        <li>Series Title</li>
    </ul>

<h3><em>Existing Quirks:</em></h3>

One quirk that I am already aware of and plan to fix in a future issue regards the update feature in the text-based format. When updating a book using the command line format, always re-input details that are not changing. Skipping fields by leaving them blank will delete the existing details from the field. This is not a problem in the GUI format, as the book to update is selected by highlighting it in the table view pane, so the existing details pre-populate in the book form.

Another quirk lies in the Add_Book function. It automatically assigns unique IDs to new books, but does not display the ID as you are creating the book. To view the ID of the new book in either format of the application, you must either view all books and find the new book at the bottom of the list, or specifically search the new book based on details you have added.

No Generative AI has been used in the creation and development of either this README or this repository.