"""Fusion Scripts and Add-Ins entry point for restoring the R01 cloud project.

Select the existing local R01 directory when prompted. Existing named project
folders and the R01 mechanical document are reused. ECAD reference linking and
package assignment are separate steps in the Fusion Electronics editor.
"""
import os
import adsk.core
import adsk.fusion


def run(_context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    if app.isOffLine:
        ui.messageBox("Fusion is offline. The local F3D and STEP files can be opened directly.")
        return
    choose = ui.createFolderDialog()
    choose.title = "Select the Zenaian Hardware R01 package directory"
    if choose.showDialog() != adsk.core.DialogResults.DialogOK:
        return
    archive = os.path.join(choose.folder, "mechanical", "ZHO-100-R01.f3d")
    if not os.path.isfile(archive):
        raise ValueError("Selected folder does not contain mechanical/ZHO-100-R01.f3d")
    projects = app.data.dataProjects
    project = next((p for p in projects if p.name == "Zenaian Hardware"), None)
    if project is None:
        project = projects.add("Zenaian Hardware")
    names = ["01 Requirements and decisions", "02 Electronics", "03 Mechanical integration", "04 Drawings and validation"]
    folders = {}
    for name in names:
        folder = project.rootFolder.dataFolders.itemByName(name)
        if folder is None:
            folder = project.rootFolder.dataFolders.add(name)
        folders[name] = folder
    mech = folders[names[2]]
    name = "ZHO-100 Observation head R01"
    if not any(f.name == name for f in mech.dataFiles):
        options = app.importManager.createFusionArchiveImportOptions(archive)
        document = app.importManager.importToNewDocument(options)
        if not document or not document.saveAs(name, mech, "Laboratory observation head R01", "Restore from reviewed archive"):
            raise RuntimeError("Fusion failed to save the imported R01 assembly")
    ui.messageBox("The project folders and mechanical design are available. In 02 Electronics create an Electronics Design and reference the matching R01 schematic and board together.")
