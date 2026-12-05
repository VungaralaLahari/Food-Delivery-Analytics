import os
import sys
import time
import comtypes.client

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FILES = [
    "Business_Insights_and_Client_Recommendations.docx",
    "Food_Delivery_Analytics_Complete_Project_Learning_Guide.docx",
]

word = comtypes.client.CreateObject("Word.Application")
word.Visible = False
word.DisplayAlerts = 0

for name in FILES:
    src = os.path.join(ROOT, name)
    pdf = os.path.splitext(src)[0] + ".pdf"
    print("Opening", src)
    doc = word.Documents.Open(src, ReadOnly=False)
    try:
        # Update all fields, including the TOC, then repaginate.
        doc.Fields.Update()
        try:
            if doc.TablesOfContents.Count > 0:
                doc.TablesOfContents(1).Update()
        except Exception as exc:
            print("TOC update warning:", exc)
        doc.Repaginate()
        # Save the updated docx so the TOC cache is preserved.
        doc.Save()
        print("Exporting", pdf)
        doc.ExportAsFixedFormat(
            OutputFileName=pdf,
            ExportFormat=17,  # wdExportFormatPDF
            OpenAfterExport=False,
            OptimizeFor=0,  # print
            Range=0,  # all document
            From=0,
            To=0,
            Item=0,  # document
            IncludeDocProps=True,
            KeepIRM=True,
            CreateBookmarks=1,  # headings
            DocStructureTags=True,
            BitmapMissingFonts=True,
            UseISO19005_1=False,
        )
        print("Pages:", doc.ComputeStatistics(2))  # wdStatisticPages
    finally:
        doc.Close(SaveChanges=0)

word.Quit()
print("Done")
