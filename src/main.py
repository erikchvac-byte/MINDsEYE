#!/usr/bin/env python3
"""
MINDsEYE - Simple Mind Mapping Tool
A desktop application for personal brainstorming and note-taking
"""

import sys
import os
import json
from PyQt5.QtWidgets import (QApplication, QMainWindow, QGraphicsView, QGraphicsScene,
                             QGraphicsItem, QGraphicsRectItem, QGraphicsTextItem, 
                             QGraphicsLineItem, QFileDialog, QMenu, QAction, 
                             QToolBar, QStatusBar, QMessageBox, QInputDialog)
from PyQt5.QtCore import Qt, QRectF, QPointF, pyqtSignal
from PyQt5.QtGui import QPen, QBrush, QColor, QFont, QPainter, QTransform
import uuid

class MindMapNode(QGraphicsRectItem):
    """Represents a node in the mind map"""
    
    def __init__(self, text="", x=0, y=0, width=120, height=60):
        super().__init__(x, y, width, height)
        self.setFlags(QGraphicsItem.ItemIsMovable | QGraphicsItem.ItemIsSelectable | QGraphicsItem.ItemSendsGeometryChanges)
        self.setAcceptHoverEvents(True)
        self.setBrush(QBrush(QColor(255, 255, 200)))
        self.setPen(QPen(QColor(0, 0, 0), 1))
        
        # Create text item inside the node
        self.text_item = QGraphicsTextItem(text, self)
        self.text_item.setPos(10, 10)
        self.text_item.setTextWidth(width - 20)
        
        # Store node data
        self.node_id = str(uuid.uuid4())
        self.text = text
        self.edges = []
        
    def set_text(self, text):
        """Update node text"""
        self.text = text
        self.text_item.setPlainText(text)
        
    def paint(self, painter, option, widget=None):
        """Custom painting for the node"""
        # Draw rounded rectangle
        painter.setPen(self.pen())
        painter.setBrush(self.brush())
        painter.drawRoundedRect(self.rect(), 10, 10)
        
        # Draw text
        painter.setPen(Qt.black)
        painter.setFont(QFont("Arial", 10))
        painter.drawText(self.rect(), Qt.AlignCenter, self.text)
        
    def get_text(self):
        """Get the text content of the node"""
        return self.text_item.toPlainText()

class MindMapEdge(QGraphicsLineItem):
    """Represents an edge/connection between nodes"""
    
    def __init__(self, start_node, end_node):
        super().__init__()
        self.start_node = start_node
        self.end_node = end_node
        self.setPen(QPen(QColor(100, 100, 100), 2))
        self.setFlag(QGraphicsItem.ItemIsSelectable, True)
        
        # Update position
        self.update_position()
        
    def update_position(self):
        """Update edge position based on connected nodes"""
        start_pos = self.start_node.scenePos()
        end_pos = self.end_node.scenePos()
        
        # Calculate center points of nodes
        start_center = QPointF(
            start_pos.x() + self.start_node.rect().width() / 2,
            start_pos.y() + self.start_node.rect().height() / 2
        )
        end_center = QPointF(
            end_pos.x() + self.end_node.rect().width() / 2,
            end_pos.y() + self.end_node.rect().height() / 2
        )
        
        self.setLine(start_center.x(), start_center.y(), end_center.x(), end_center.y())

class MindMapScene(QGraphicsScene):
    """Custom scene for the mind map"""
    
    def __init__(self):
        super().__init__()
        self.nodes = []
        self.edges = []
        self.setStickyDrag(True)
        
    def add_node(self, text="", x=0, y=0):
        """Add a new node to the scene"""
        node = MindMapNode(text, x, y)
        self.addItem(node)
        self.nodes.append(node)
        return node
        
    def add_edge(self, start_node, end_node):
        """Add a new edge between two nodes"""
        edge = MindMapEdge(start_node, end_node)
        self.addItem(edge)
        self.edges.append(edge)
        start_node.edges.append(edge)
        end_node.edges.append(edge)
        return edge
        
    def remove_node(self, node):
        """Remove a node and its associated edges"""
        # Remove associated edges
        for edge in node.edges[:]:  # Create a copy to avoid modifying during iteration
            self.removeItem(edge)
            self.edges.remove(edge)
        # Remove the node
        self.removeItem(node)
        self.nodes.remove(node)
        
    def save_to_file(self, filename):
        """Save the mind map to a JSON file"""
        data = {
            "nodes": [
                {
                    "id": node.node_id,
                    "text": node.get_text(),
                    "x": node.scenePos().x(),
                    "y": node.scenePos().y(),
                    "width": node.rect().width(),
                    "height": node.rect().height()
                }
                for node in self.nodes
            ],
            "edges": [
                {
                    "start_node_id": edge.start_node.node_id,
                    "end_node_id": edge.end_node.node_id
                }
                for edge in self.edges
            ]
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
            
    def load_from_file(self, filename):
        """Load a mind map from a JSON file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                
            # Clear existing content
            self.clear()
            self.nodes = []
            self.edges = []
            
            # Create nodes
            node_map = {}
            for node_data in data["nodes"]:
                node = self.add_node(node_data["text"], node_data["x"], node_data["y"])
                node.setRect(0, 0, node_data["width"], node_data["height"])
                node.node_id = node_data["id"]
                node_map[node_data["id"]] = node
                
            # Create edges
            for edge_data in data["edges"]:
                start_node = node_map.get(edge_data["start_node_id"])
                end_node = node_map.get(edge_data["end_node_id"])
                if start_node and end_node:
                    self.add_edge(start_node, end_node)
                    
        except FileNotFoundError:
            # File doesn't exist, create empty mind map
            pass
        except Exception as e:
            print(f"Error loading file: {e}")

class MindMapWindow(QMainWindow):
    """Main window for the mind mapping application"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MINDsEYE - Mind Mapping Tool")
        self.setGeometry(100, 100, 1200, 800)
        
        # Create central widget and layout
        self.view = QGraphicsView()
        self.scene = MindMapScene()
        self.view.setScene(self.scene)
        self.setCentralWidget(self.view)
        
        # Create menu bar
        self.create_menus()
        
        # Create toolbar
        self.create_toolbar()
        
        # Create status bar
        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)
        
        # Initialize with a sample node
        self.scene.add_node("Welcome to MINDsEYE", 500, 300)
        
    def create_menus(self):
        """Create the menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        new_action = QAction("New", self)
        new_action.setShortcut("Ctrl+N")
        new_action.triggered.connect(self.new_mindmap)
        file_menu.addAction(new_action)
        
        open_action = QAction("Open", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self.open_mindmap)
        file_menu.addAction(open_action)
        
        save_action = QAction("Save", self)
        save_action.setShortcut("Ctrl+S")
        save_action.triggered.connect(self.save_mindmap)
        file_menu.addAction(save_action)
        
        save_as_action = QAction("Save As", self)
        save_as_action.setShortcut("Ctrl+Shift+S")
        save_as_action.triggered.connect(self.save_mindmap_as)
        file_menu.addAction(save_as_action)
        
        export_menu = QMenu("Export", self)
        export_png = QAction("Export as PNG", self)
        export_png.triggered.connect(self.export_as_png)
        export_menu.addAction(export_png)
        
        export_jpg = QAction("Export as JPG", self)
        export_jpg.triggered.connect(self.export_as_jpg)
        export_menu.addAction(export_jpg)
        
        file_menu.addMenu(export_menu)
        
        quit_action = QAction("Quit", self)
        quit_action.setShortcut("Ctrl+Q")
        quit_action.triggered.connect(self.close)
        file_menu.addAction(quit_action)
        
        # Edit menu
        edit_menu = menubar.addMenu("Edit")
        
        add_node_action = QAction("Add Node", self)
        add_node_action.setShortcut("Ctrl+Shift+N")
        add_node_action.triggered.connect(self.add_node)
        edit_menu.addAction(add_node_action)
        
        delete_action = QAction("Delete Selected", self)
        delete_action.setShortcut("Delete")
        delete_action.triggered.connect(self.delete_selected)
        edit_menu.addAction(delete_action)
        
        # View menu
        view_menu = menubar.addMenu("View")
        
        zoom_in_action = QAction("Zoom In", self)
        zoom_in_action.setShortcut("Ctrl++")
        zoom_in_action.triggered.connect(self.zoom_in)
        view_menu.addAction(zoom_in_action)
        
        zoom_out_action = QAction("Zoom Out", self)
        zoom_out_action.setShortcut("Ctrl+-")
        zoom_out_action.triggered.connect(self.zoom_out)
        view_menu.addAction(zoom_out_action)
        
        reset_zoom_action = QAction("Reset Zoom", self)
        reset_zoom_action.setShortcut("Ctrl+0")
        reset_zoom_action.triggered.connect(self.reset_zoom)
        view_menu.addAction(reset_zoom_action)
        
    def create_toolbar(self):
        """Create the toolbar"""
        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)
        
        add_node_btn = QAction("Add Node", self)
        add_node_btn.triggered.connect(self.add_node)
        toolbar.addAction(add_node_btn)
        
        delete_btn = QAction("Delete", self)
        delete_btn.triggered.connect(self.delete_selected)
        toolbar.addAction(delete_btn)
        
        toolbar.addSeparator()
        
        zoom_in_btn = QAction("Zoom In", self)
        zoom_in_btn.triggered.connect(self.zoom_in)
        toolbar.addAction(zoom_in_btn)
        
        zoom_out_btn = QAction("Zoom Out", self)
        zoom_out_btn.triggered.connect(self.zoom_out)
        toolbar.addAction(zoom_out_btn)
        
    def new_mindmap(self):
        """Create a new mind map"""
        reply = QMessageBox.question(self, "New Mind Map", 
                                   "Are you sure you want to create a new mind map? All unsaved changes will be lost.",
                                   QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.scene.clear()
            self.scene.nodes = []
            self.scene.edges = []
            self.scene.add_node("New Mind Map", 500, 300)
            
    def open_mindmap(self):
        """Open an existing mind map file"""
        filename, _ = QFileDialog.getOpenFileName(self, "Open Mind Map", "", "JSON Files (*.json)")
        if filename:
            self.scene.load_from_file(filename)
            
    def save_mindmap(self):
        """Save the current mind map"""
        filename, _ = QFileDialog.getSaveFileName(self, "Save Mind Map", "", "JSON Files (*.json)")
        if filename:
            if not filename.endswith('.json'):
                filename += '.json'
            self.scene.save_to_file(filename)
            
    def save_mindmap_as(self):
        """Save the mind map with a new name"""
        filename, _ = QFileDialog.getSaveFileName(self, "Save Mind Map As", "", "JSON Files (*.json)")
        if filename:
            if not filename.endswith('.json'):
                filename += '.json'
            self.scene.save_to_file(filename)
            
    def export_as_png(self):
        """Export the mind map as PNG"""
        filename, _ = QFileDialog.getSaveFileName(self, "Export as PNG", "", "PNG Files (*.png)")
        if filename:
            if not filename.endswith('.png'):
                filename += '.png'
            self.export_scene_to_image(filename, "PNG")
            
    def export_as_jpg(self):
        """Export the mind map as JPG"""
        filename, _ = QFileDialog.getSaveFileName(self, "Export as JPG", "", "JPG Files (*.jpg)")
        if filename:
            if not filename.endswith('.jpg'):
                filename += '.jpg'
            self.export_scene_to_image(filename, "JPG")
            
    def export_scene_to_image(self, filename, format):
        """Export the scene to an image file"""
        # Create a pixmap of the scene
        pixmap = self.scene.grab()
        pixmap.save(filename, format)
        
    def add_node(self):
        """Add a new node to the mind map"""
        text, ok = QInputDialog.getText(self, "Add Node", "Enter node text:")
        if ok and text:
            # Add node at a position near the center
            node = self.scene.add_node(text, 500, 300)
            # Select the new node
            node.setSelected(True)
            
    def delete_selected(self):
        """Delete selected items"""
        selected_items = self.scene.selectedItems()
        if selected_items:
            reply = QMessageBox.question(self, "Delete Items", 
                                       "Are you sure you want to delete the selected items?",
                                       QMessageBox.Yes | QMessageBox.No)
            if reply == QMessageBox.Yes:
                for item in selected_items:
                    if isinstance(item, MindMapNode):
                        self.scene.remove_node(item)
                    elif isinstance(item, MindMapEdge):
                        self.scene.removeItem(item)
                        self.scene.edges.remove(item)
                        
    def zoom_in(self):
        """Zoom in the view"""
        self.view.scale(1.2, 1.2)
        
    def zoom_out(self):
        """Zoom out the view"""
        self.view.scale(0.8, 0.8)
        
    def reset_zoom(self):
        """Reset the view zoom"""
        self.view.resetTransform()
        
    def keyPressEvent(self, event):
        """Handle key press events"""
        if event.key() == Qt.Key_Delete:
            self.delete_selected()
        elif event.key() == Qt.Key_N and event.modifiers() == Qt.ControlModifier:
            self.add_node()
        else:
            super().keyPressEvent(event)

def main():
    """Main function to start the application"""
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName("MINDsEYE")
    app.setApplicationVersion("1.0")
    
    # Create and show the main window
    window = MindMapWindow()
    window.show()
    
    # Run the application
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()