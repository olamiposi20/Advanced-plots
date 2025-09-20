import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import warnings
warnings.filterwarnings('ignore')

# Set seaborn style
sns.set_style("whitegrid")
sns.set_palette("husl")

class AdvancedSeabornVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Seaborn Visualizations")
        self.root.geometry("1400x900")
        self.root.configure(bg='#f8f9fa')
        
        # Initialize data
        self.df = None
        self.current_figure = None
        
        # Setup the UI
        self.setup_ui()
        
        # Load sample data
        self.load_sample_data()
        
    def setup_ui(self):
        # Create main frames
        control_frame = tk.Frame(self.root, bg='#2c3e50', width=300, height=900)
        control_frame.pack(side=tk.LEFT, fill=tk.Y)
        control_frame.pack_propagate(False)
        
        display_frame = tk.Frame(self.root, bg='#ecf0f1', width=1100, height=900)
        display_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        display_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(control_frame, text="Advanced Seaborn Visualizations", 
                              font=('Helvetica', 16, 'bold'), bg='#2c3e50', fg='#ecf0f1')
        title_label.pack(pady=20)
        
        # Data control section
        data_frame = tk.LabelFrame(control_frame, text="Data Control", 
                                  font=('Helvetica', 12, 'bold'), bg='#2c3e50', fg='#ecf0f1')
        data_frame.pack(pady=10, padx=15, fill=tk.X)
        
        tk.Button(data_frame, text="Load CSV File", command=self.load_csv, 
                 bg='#3498db', fg='white', font=('Helvetica', 10), 
                 relief=tk.FLAT, padx=10, pady=5).pack(pady=10, padx=10, fill=tk.X)
        
        tk.Button(data_frame, text="Use Sample Data", command=self.load_sample_data, 
                 bg='#2ecc71', fg='white', font=('Helvetica', 10), 
                 relief=tk.FLAT, padx=10, pady=5).pack(pady=10, padx=10, fill=tk.X)
        
        # Visualization options
        vis_frame = tk.LabelFrame(control_frame, text="Advanced Visualization Types", 
                                 font=('Helvetica', 12, 'bold'), bg='#2c3e50', fg='#ecf0f1')
        vis_frame.pack(pady=10, padx=15, fill=tk.X)
        
        # Advanced plot type selection
        plot_types = [
            "Pair Plot", "Joint Plot", "Violin Plot", "Swarm Plot", 
            "Boxen Plot", "Heatmap", "Cluster Map", "Facet Grid",
            "Regression Plot", "Categorical Plot", "Distribution Plot", "KDE Plot"
        ]
        
        self.plot_var = tk.StringVar(value=plot_types[0])
        
        for plot_type in plot_types:
            tk.Radiobutton(vis_frame, text=plot_type, variable=self.plot_var, 
                          value=plot_type, bg='#2c3e50', fg='#ecf0f1', 
                          font=('Helvetica', 10), selectcolor='#34495e',
                          command=self.update_plot).pack(anchor=tk.W, padx=15, pady=5)
        
        # Column selection
        col_frame = tk.LabelFrame(control_frame, text="Column Selection", 
                                 font=('Helvetica', 12, 'bold'), bg='#2c3e50', fg='#ecf0f1')
        col_frame.pack(pady=10, padx=15, fill=tk.X)
        
        tk.Label(col_frame, text="X-axis Column:", bg='#2c3e50', fg='#bdc3c7',
                font=('Helvetica', 10)).pack(anchor=tk.W, padx=10, pady=5)
        
        self.x_var = tk.StringVar()
        self.x_combo = ttk.Combobox(col_frame, textvariable=self.x_var, state="readonly")
        self.x_combo.pack(padx=10, pady=5, fill=tk.X)
        
        tk.Label(col_frame, text="Y-axis Column:", bg='#2c3e50', fg='#bdc3c7',
                font=('Helvetica', 10)).pack(anchor=tk.W, padx=10, pady=5)
        
        self.y_var = tk.StringVar()
        self.y_combo = ttk.Combobox(col_frame, textvariable=self.y_var, state="readonly")
        self.y_combo.pack(padx=10, pady=5, fill=tk.X)
        
        tk.Label(col_frame, text="Hue Column:", bg='#2c3e50', fg='#bdc3c7',
                font=('Helvetica', 10)).pack(anchor=tk.W, padx=10, pady=5)
        
        self.hue_var = tk.StringVar()
        self.hue_combo = ttk.Combobox(col_frame, textvariable=self.hue_var, state="readonly")
        self.hue_combo.pack(padx=10, pady=5, fill=tk.X)
        
        # Style options
        style_frame = tk.LabelFrame(control_frame, text="Style Options", 
                                   font=('Helvetica', 12, 'bold'), bg='#2c3e50', fg='#ecf0f1')
        style_frame.pack(pady=10, padx=15, fill=tk.X)
        
        tk.Label(style_frame, text="Seaborn Style:", bg='#2c3e50', fg='#bdc3c7',
                font=('Helvetica', 10)).pack(anchor=tk.W, padx=10, pady=5)
        
        self.style_var = tk.StringVar(value="whitegrid")
        styles = ["whitegrid", "darkgrid", "white", "dark", "ticks"]
        style_combo = ttk.Combobox(style_frame, textvariable=self.style_var, values=styles, state="readonly")
        style_combo.pack(padx=10, pady=5, fill=tk.X)
        style_combo.bind("<<ComboboxSelected>>", self.change_style)
        
        tk.Label(style_frame, text="Color Palette:", bg='#2c3e50', fg='#bdc3c7',
                font=('Helvetica', 10)).pack(anchor=tk.W, padx=10, pady=5)
        
        self.palette_var = tk.StringVar(value="husl")
        palettes = ["husl", "deep", "muted", "bright", "pastel", "dark", "colorblind", "viridis", "plasma"]
        palette_combo = ttk.Combobox(style_frame, textvariable=self.palette_var, values=palettes, state="readonly")
        palette_combo.pack(padx=10, pady=5, fill=tk.X)
        palette_combo.bind("<<ComboboxSelected>>", self.change_palette)
        
        # Plot button
        tk.Button(control_frame, text="Generate Visualization", command=self.update_plot, 
                 bg='#e74c3c', fg='white', font=('Helvetica', 12, 'bold'),
                 relief=tk.FLAT, padx=10, pady=8).pack(pady=20, padx=15, fill=tk.X)
        
        # Display area for the plot
        self.figure_frame = tk.Frame(display_frame, bg='#ecf0f1')
        self.figure_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Data info
        info_frame = tk.Frame(display_frame, bg='#ecf0f1')
        info_frame.pack(fill=tk.X, padx=15, pady=5)
        
        self.info_label = tk.Label(info_frame, text="No data loaded", 
                                  font=('Helvetica', 10), bg='#ecf0f1', fg='#7f8c8d')
        self.info_label.pack(side=tk.LEFT)
        
        # Add a save button
        tk.Button(info_frame, text="Save Visualization", command=self.save_plot, 
                 bg='#9b59b6', fg='white', font=('Helvetica', 10),
                 relief=tk.FLAT, padx=10, pady=5).pack(side=tk.RIGHT)
        
    def change_style(self, event=None):
        sns.set_style(self.style_var.get())
        self.update_plot()
        
    def change_palette(self, event=None):
        sns.set_palette(self.palette_var.get())
        self.update_plot()
    
    def load_csv(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        if file_path:
            try:
                self.df = pd.read_csv(file_path)
                self.update_column_combos()
                self.show_data_info()
                messagebox.showinfo("Success", f"Data loaded successfully with {len(self.df)} rows and {len(self.df.columns)} columns")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load CSV file: {str(e)}")
    
    def load_sample_data(self):
        # Create a more comprehensive sample dataset
        np.random.seed(42)
        n = 300
        
        categories = ['A', 'B', 'C', 'D']
        regions = ['North', 'South', 'East', 'West']
        
        self.df = pd.DataFrame({
            'Date': pd.date_range('2023-01-01', periods=n, freq='D'),
            'Sales': np.random.normal(1000, 200, n).cumsum(),
            'Profit': np.random.normal(200, 50, n).cumsum(),
            'Customers': np.random.randint(50, 300, n),
            'Temperature': np.random.normal(25, 8, n),
            'Humidity': np.random.normal(60, 15, n),
            'Category': np.random.choice(categories, n),
            'Region': np.random.choice(regions, n),
            'Age_Group': np.random.choice(['18-25', '26-35', '36-45', '46-55', '55+'], n),
            'Satisfaction': np.random.randint(1, 11, n),
            'Marketing_Spend': np.random.normal(500, 100, n),
            'Website_Visits': np.random.poisson(200, n)
        })
        
        self.update_column_combos()
        self.show_data_info()
        
    def update_column_combos(self):
        if self.df is not None:
            numeric_cols = list(self.df.select_dtypes(include=[np.number]).columns)
            all_cols = list(self.df.columns)
            cat_cols = list(self.df.select_dtypes(include=['object', 'category']).columns)
            
            self.x_combo['values'] = all_cols
            self.y_combo['values'] = numeric_cols
            self.hue_combo['values'] = [''] + cat_cols
            
            # Set default values
            if len(all_cols) >= 2:
                self.x_var.set(all_cols[0])
                if numeric_cols:
                    self.y_var.set(numeric_cols[0])
                if cat_cols:
                    self.hue_var.set(cat_cols[0])
    
    def show_data_info(self):
        if self.df is not None:
            info_text = f"Data: {len(self.df)} rows, {len(self.df.columns)} columns"
            self.info_label.config(text=info_text)
    
    def update_plot(self):
        if self.df is None:
            messagebox.showwarning("Warning", "Please load data first")
            return
        
        # Clear previous figure
        for widget in self.figure_frame.winfo_children():
            widget.destroy()
        
        # Create new figure
        fig = plt.Figure(figsize=(12, 8), dpi=100)
        
        plot_type = self.plot_var.get()
        
        try:
            if plot_type == "Pair Plot":
                self.create_pair_plot(fig)
            elif plot_type == "Joint Plot":
                self.create_joint_plot(fig)
            elif plot_type == "Violin Plot":
                self.create_violin_plot(fig)
            elif plot_type == "Swarm Plot":
                self.create_swarm_plot(fig)
            elif plot_type == "Boxen Plot":
                self.create_boxen_plot(fig)
            elif plot_type == "Heatmap":
                self.create_heatmap(fig)
            elif plot_type == "Cluster Map":
                self.create_cluster_map(fig)
            elif plot_type == "Facet Grid":
                self.create_facet_grid(fig)
            elif plot_type == "Regression Plot":
                self.create_regression_plot(fig)
            elif plot_type == "Categorical Plot":
                self.create_cat_plot(fig)
            elif plot_type == "Distribution Plot":
                self.create_dist_plot(fig)
            elif plot_type == "KDE Plot":
                self.create_kde_plot(fig)
                
            fig.tight_layout()
            
            # Embed the plot in Tkinter
            canvas = FigureCanvasTkAgg(fig, master=self.figure_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            self.current_figure = fig
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create plot: {str(e)}")
    
    def create_pair_plot(self, fig):
        numeric_df = self.df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) < 2:
            messagebox.showwarning("Warning", "Need at least 2 numeric columns for pair plot")
            return
        
        # Create a grid of subplots
        n_cols = min(4, len(numeric_df.columns))
        n_rows = (len(numeric_df.columns) + n_cols - 1) // n_cols
        
        for i, col1 in enumerate(numeric_df.columns):
            for j, col2 in enumerate(numeric_df.columns):
                if i * n_cols + j >= n_cols * n_rows:
                    break
                    
                ax = fig.add_subplot(n_rows, n_cols, i * n_cols + j + 1)
                if i == j:
                    sns.histplot(data=self.df, x=col1, kde=True, ax=ax)
                else:
                    sns.scatterplot(data=self.df, x=col1, y=col2, hue=self.hue_var.get() if self.hue_var.get() else None, ax=ax)
                ax.set_title(f"{col1} vs {col2}" if i != j else f"Distribution of {col1}")
        
        fig.suptitle("Pair Plot of Numeric Variables", fontsize=16)
    
    def create_joint_plot(self, fig):
        x_col = self.x_var.get()
        y_col = self.y_var.get()
        
        if not x_col or not y_col:
            messagebox.showwarning("Warning", "Please select both X and Y columns")
            return
        
        ax = fig.add_subplot(111)
        sns.scatterplot(data=self.df, x=x_col, y=y_col, hue=self.hue_var.get() if self.hue_var.get() else None, ax=ax)
        
        # Add marginal distributions
        fig.subplots_adjust(right=0.8)
        ax_histx = fig.add_axes([0.8, 0.1, 0.15, 0.6])
        ax_histy = fig.add_axes([0.1, 0.8, 0.6, 0.15])
        
        sns.histplot(data=self.df, x=x_col, kde=True, ax=ax_histx)
        sns.histplot(data=self.df, y=y_col, kde=True, ax=ax_histy)
        
        ax_histx.set_title(f"Distribution of {x_col}")
        ax_histy.set_title(f"Distribution of {y_col}")
        fig.suptitle(f"Joint Plot: {x_col} vs {y_col}", fontsize=16)
    
    def create_violin_plot(self, fig):
        x_col = self.x_var.get()
        y_col = self.y_var.get()
        
        if not x_col or not y_col:
            messagebox.showwarning("Warning", "Please select both X and Y columns")
            return
        
        ax = fig.add_subplot(111)
        sns.violinplot(data=self.df, x=x_col, y=y_col, hue=self.hue_var.get() if self.hue_var.get() else None, ax=ax)
        ax.set_title(f"Violin Plot: {y_col} by {x_col}", fontsize=16)
        plt.setp(ax.get_xticklabels(), rotation=45)
    
    def create_swarm_plot(self, fig):
        x_col = self.x_var.get()
        y_col = self.y_var.get()
        
        if not x_col or not y_col:
            messagebox.showwarning("Warning", "Please select both X and Y columns")
            return
        
        ax = fig.add_subplot(111)
        sns.swarmplot(data=self.df, x=x_col, y=y_col, hue=self.hue_var.get() if self.hue_var.get() else None, ax=ax)
        ax.set_title(f"Swarm Plot: {y_col} by {x_col}", fontsize=16)
        plt.setp(ax.get_xticklabels(), rotation=45)
    
    def create_boxen_plot(self, fig):
        x_col = self.x_var.get()
        y_col = self.y_var.get()
        
        if not x_col or not y_col:
            messagebox.showwarning("Warning", "Please select both X and Y columns")
            return
        
        ax = fig.add_subplot(111)
        sns.boxenplot(data=self.df, x=x_col, y=y_col, hue=self.hue_var.get() if self.hue_var.get() else None, ax=ax)
        ax.set_title(f"Boxen Plot: {y_col} by {x_col}", fontsize=16)
        plt.setp(ax.get_xticklabels(), rotation=45)
    
    def create_heatmap(self, fig):
        numeric_df = self.df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) < 2:
            messagebox.showwarning("Warning", "Need at least 2 numeric columns for heatmap")
            return
        
        corr = numeric_df.corr()
        ax = fig.add_subplot(111)
        sns.heatmap(corr, annot=True, cmap='coolwarm', center=0, ax=ax)
        ax.set_title("Correlation Heatmap", fontsize=16)
    
    def create_cluster_map(self, fig):
        numeric_df = self.df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) < 2:
            messagebox.showwarning("Warning", "Need at least 2 numeric columns for cluster map")
            return
        
        # Create a new figure for the clustermap
        clustergrid = sns.clustermap(numeric_df.corr(), annot=True, cmap='viridis', figsize=(10, 8))
        
        # Close the automatically created figure
        plt.close(clustergrid.fig)
        
        # Add the clustermap to our figure
        ax = fig.add_subplot(111)
        ax.imshow(clustergrid.data2d, cmap='viridis')
        ax.set_xticks(range(len(numeric_df.columns)))
        ax.set_yticks(range(len(numeric_df.columns)))
        ax.set_xticklabels(numeric_df.columns, rotation=45)
        ax.set_yticklabels(numeric_df.columns)
        ax.set_title("Cluster Map of Correlations", fontsize=16)
        
        # Add colorbar
        plt.colorbar(ax.images[0], ax=ax)
    
    def create_facet_grid(self, fig):
        x_col = self.x_var.get()
        y_col = self.y_var.get()
        hue_col = self.hue_var.get()
        
        if not x_col or not y_col or not hue_col:
            messagebox.showwarning("Warning", "Please select X, Y, and Hue columns for facet grid")
            return
        
        # Create a FacetGrid manually
        unique_cats = self.df[hue_col].unique()
        n_cats = len(unique_cats)
        n_cols = min(3, n_cats)
        n_rows = (n_cats + n_cols - 1) // n_cols
        
        for i, cat in enumerate(unique_cats):
            ax = fig.add_subplot(n_rows, n_cols, i+1)
            subset = self.df[self.df[hue_col] == cat]
            sns.scatterplot(data=subset, x=x_col, y=y_col, ax=ax)
            ax.set_title(f"{hue_col}: {cat}")
        
        fig.suptitle(f"Facet Grid: {y_col} vs {x_col} by {hue_col}", fontsize=16)
    
    def create_regression_plot(self, fig):
        x_col = self.x_var.get()
        y_col = self.y_var.get()
        
        if not x_col or not y_col:
            messagebox.showwarning("Warning", "Please select both X and Y columns")
            return
        
        ax = fig.add_subplot(111)
        sns.regplot(data=self.df, x=x_col, y=y_col, ax=ax)
        ax.set_title(f"Regression Plot: {y_col} vs {x_col}", fontsize=16)
    
    def create_cat_plot(self, fig):
        x_col = self.x_var.get()
        y_col = self.y_var.get()
        
        if not x_col or not y_col:
            messagebox.showwarning("Warning", "Please select both X and Y columns")
            return
        
        ax = fig.add_subplot(111)
        sns.catplot(data=self.df, x=x_col, y=y_col, hue=self.hue_var.get() if self.hue_var.get() else None, 
                   kind="bar", ax=ax)
        ax.set_title(f"Categorical Plot: {y_col} by {x_col}", fontsize=16)
        plt.setp(ax.get_xticklabels(), rotation=45)
    
    def create_dist_plot(self, fig):
        x_col = self.x_var.get()
        
        if not x_col:
            messagebox.showwarning("Warning", "Please select a column for distribution plot")
            return
        
        ax = fig.add_subplot(111)
        sns.histplot(data=self.df, x=x_col, kde=True, hue=self.hue_var.get() if self.hue_var.get() else None, ax=ax)
        ax.set_title(f"Distribution Plot of {x_col}", fontsize=16)
    
    def create_kde_plot(self, fig):
        x_col = self.x_var.get()
        y_col = self.y_var.get()
        
        if not x_col or not y_col:
            messagebox.showwarning("Warning", "Please select both X and Y columns")
            return
        
        ax = fig.add_subplot(111)
        sns.kdeplot(data=self.df, x=x_col, y=y_col, hue=self.hue_var.get() if self.hue_var.get() else None, ax=ax)
        ax.set_title(f"KDE Plot: {x_col} vs {y_col}", fontsize=16)
    
    def save_plot(self):
        if self.current_figure:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("PDF files", "*.pdf"), ("SVG files", "*.svg")]
            )
            if file_path:
                try:
                    self.current_figure.savefig(file_path, dpi=300, bbox_inches='tight')
                    messagebox.showinfo("Success", f"Visualization saved successfully to {file_path}")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to save visualization: {str(e)}")
        else:
            messagebox.showwarning("Warning", "No visualization to save")

if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedSeabornVisualizer(root)
    root.mainloop()