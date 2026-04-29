import qrcode
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os

class QRGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("QR Code Generator")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # Style
        style = ttk.Style()
        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TButton", font=("Segoe UI", 10))
        style.configure("TNotebook", font=("Segoe UI", 10))
        style.configure("TNotebook.Tab", font=("Segoe UI", 10))
        
        # Logo path
        self.logo_path = None
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Tab 1: URL QR Code
        self.url_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.url_tab, text="  URL/Text  ")
        self.setup_url_tab()
        
        # Tab 2: WiFi QR Code
        self.wifi_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.wifi_tab, text="  WiFi  ")
        self.setup_wifi_tab()
        
    def setup_url_tab(self):
        # Title
        title_label = ttk.Label(self.url_tab, text="URL/Text QR Code", font=("Segoe UI", 14, "bold"))
        title_label.pack(pady=10)
        
        # URL Input
        ttk.Label(self.url_tab, text="Enter URL or Text:").pack(anchor="w", padx=20)
        self.url_entry = ttk.Entry(self.url_tab, width=50, font=("Segoe UI", 10))
        self.url_entry.pack(padx=20, pady=5, fill="x")
        self.url_entry.insert(0, "https://velorasolutions.eu/book")
        
        # Logo Section
        ttk.Label(self.url_tab, text="Logo (optional):").pack(anchor="w", padx=20, pady=(15, 0))
        
        logo_frame = ttk.Frame(self.url_tab)
        logo_frame.pack(padx=20, pady=5, fill="x")
        
        ttk.Button(logo_frame, text="Select Logo", command=self.select_logo).pack(side="left")
        ttk.Button(logo_frame, text="Clear", command=self.clear_logo).pack(side="left", padx=5)
        
        self.logo_preview_label = ttk.Label(self.url_tab, text="No logo selected")
        self.logo_preview_label.pack(pady=5)
        
        # Error Correction Level
        ttk.Label(self.url_tab, text="Error Correction:").pack(anchor="w", padx=20, pady=(15, 0))
        self.error_correction = tk.StringVar(value="H")
        error_frame = ttk.Frame(self.url_tab)
        error_frame.pack(padx=20, pady=5, fill="x")
        
        ttk.Radiobutton(error_frame, text="Low (7%)", variable=self.error_correction, value="L").pack(side="left")
        ttk.Radiobutton(error_frame, text="Medium (15%)", variable=self.error_correction, value="M").pack(side="left", padx=5)
        ttk.Radiobutton(error_frame, text="Quartile (25%)", variable=self.error_correction, value="Q").pack(side="left")
        ttk.Radiobutton(error_frame, text="High (30%)", variable=self.error_correction, value="H").pack(side="left", padx=5)
        
        # Colors
        ttk.Label(self.url_tab, text="Colors:").pack(anchor="w", padx=20, pady=(15, 0))
        
        color_frame = ttk.Frame(self.url_tab)
        color_frame.pack(padx=20, pady=5, fill="x")
        
        ttk.Label(color_frame, text="Fill:").pack(side="left")
        self.fill_color = tk.StringVar(value="black")
        ttk.Entry(color_frame, textvariable=self.fill_color, width=10).pack(side="left", padx=5)
        
        ttk.Label(color_frame, text="Background:").pack(side="left", padx=(15, 0))
        self.back_color = tk.StringVar(value="white")
        ttk.Entry(color_frame, textvariable=self.back_color, width=10).pack(side="left", padx=5)
        
        # Generate Button
        ttk.Button(self.url_tab, text="Generate QR Code", command=self.generate_url_qr).pack(pady=20)
        
        # Status
        self.url_status_label = ttk.Label(self.url_tab, text="")
        self.url_status_label.pack(pady=5)
        
    def setup_wifi_tab(self):
        # Title
        title_label = ttk.Label(self.wifi_tab, text="WiFi QR Code", font=("Segoe UI", 14, "bold"))
        title_label.pack(pady=10)
        
        # Network Name (SSID)
        ttk.Label(self.wifi_tab, text="Network Name (SSID):").pack(anchor="w", padx=20)
        self.ssid_entry = ttk.Entry(self.wifi_tab, width=40, font=("Segoe UI", 10))
        self.ssid_entry.pack(padx=20, pady=5, fill="x")
        
        # Password
        ttk.Label(self.wifi_tab, text="Password:").pack(anchor="w", padx=20)
        self.wifi_password_entry = ttk.Entry(self.wifi_tab, width=40, font=("Segoe UI", 10), show="*")
        self.wifi_password_entry.pack(padx=20, pady=5, fill="x")
        
        # Show/Hide password checkbox
        self.show_password = tk.BooleanVar(value=False)
        ttk.Checkbutton(self.wifi_tab, text="Show password", variable=self.show_password, 
                        command=self.toggle_wifi_password).pack(anchor="w", padx=20, pady=5)
        
        # Security Type
        ttk.Label(self.wifi_tab, text="Security Type:").pack(anchor="w", padx=20, pady=(10, 0))
        self.security_type = tk.StringVar(value="WPA")
        security_frame = ttk.Frame(self.wifi_tab)
        security_frame.pack(padx=20, pady=5, fill="x")
        
        ttk.Radiobutton(security_frame, text="WPA/WPA2", variable=self.security_type, value="WPA").pack(side="left")
        ttk.Radiobutton(security_frame, text="WEP", variable=self.security_type, value="WEP").pack(side="left", padx=10)
        ttk.Radiobutton(security_frame, text="None", variable=self.security_type, value="nopass").pack(side="left", padx=10)
        
        # Hidden Network
        self.is_hidden = tk.BooleanVar(value=False)
        ttk.Checkbutton(self.wifi_tab, text="Hidden Network", variable=self.is_hidden).pack(anchor="w", padx=20, pady=5)
        
        # Logo for WiFi
        ttk.Label(self.wifi_tab, text="Logo (optional):").pack(anchor="w", padx=20, pady=(15, 0))
        
        wifi_logo_frame = ttk.Frame(self.wifi_tab)
        wifi_logo_frame.pack(padx=20, pady=5, fill="x")
        
        ttk.Button(wifi_logo_frame, text="Select Logo", command=self.select_wifi_logo).pack(side="left")
        ttk.Button(wifi_logo_frame, text="Clear", command=self.clear_wifi_logo).pack(side="left", padx=5)
        
        self.wifi_logo_label = ttk.Label(self.wifi_tab, text="No logo selected")
        self.wifi_logo_label.pack(pady=5)
        
        # Colors for WiFi
        ttk.Label(self.wifi_tab, text="Colors:").pack(anchor="w", padx=20, pady=(15, 0))
        
        wifi_color_frame = ttk.Frame(self.wifi_tab)
        wifi_color_frame.pack(padx=20, pady=5, fill="x")
        
        ttk.Label(wifi_color_frame, text="Fill:").pack(side="left")
        self.wifi_fill_color = tk.StringVar(value="black")
        ttk.Entry(wifi_color_frame, textvariable=self.wifi_fill_color, width=10).pack(side="left", padx=5)
        
        ttk.Label(wifi_color_frame, text="Background:").pack(side="left", padx=(15, 0))
        self.wifi_back_color = tk.StringVar(value="white")
        ttk.Entry(wifi_color_frame, textvariable=self.wifi_back_color, width=10).pack(side="left", padx=5)
        
        # Generate Button
        ttk.Button(self.wifi_tab, text="Generate WiFi QR Code", command=self.generate_wifi_qr).pack(pady=20)
        
        # Status
        self.wifi_status_label = ttk.Label(self.wifi_tab, text="")
        self.wifi_status_label.pack(pady=5)
        
    def toggle_wifi_password(self):
        if self.show_password.get():
            self.wifi_password_entry.config(show="")
        else:
            self.wifi_password_entry.config(show="*")
            
    def select_logo(self):
        file_path = filedialog.askopenfilename(
            title="Select Logo Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp"), ("All files", "*.*")]
        )
        if file_path:
            self.logo_path = file_path
            filename = os.path.basename(file_path)
            self.logo_preview_label.config(text=f"Selected: {filename}")
            
    def clear_logo(self):
        self.logo_path = None
        self.logo_preview_label.config(text="No logo selected")
        
    def select_wifi_logo(self):
        file_path = filedialog.askopenfilename(
            title="Select Logo Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp"), ("All files", "*.*")]
        )
        if file_path:
            self.wifi_logo_path = file_path
            filename = os.path.basename(file_path)
            self.wifi_logo_label.config(text=f"Selected: {filename}")
            
    def clear_wifi_logo(self):
        self.wifi_logo_path = None
        self.wifi_logo_label.config(text="No logo selected")
        
    def generate_url_qr(self):
        data = self.url_entry.get().strip()
        
        if not data:
            messagebox.showerror("Error", "Please enter URL or text")
            return
            
        try:
            error_correction_map = {
                "L": qrcode.constants.ERROR_CORRECT_L,
                "M": qrcode.constants.ERROR_CORRECT_M,
                "Q": qrcode.constants.ERROR_CORRECT_Q,
                "H": qrcode.constants.ERROR_CORRECT_H
            }
            
            error_corr = error_correction_map.get(self.error_correction.get(), qrcode.constants.ERROR_CORRECT_H)
            
            qr = qrcode.QRCode(
                version=1,
                error_correction=error_corr,
                box_size=10,
                border=4,
            )
            qr.add_data(data)
            qr.make(fit=True)
            
            fill = self.fill_color.get() or "black"
            back = self.back_color.get() or "white"
            img = qr.make_image(fill_color=fill, back_color=back)
            
            if self.logo_path and os.path.exists(self.logo_path):
                logo = Image.open(self.logo_path)
                logo_size = 80
                logo = logo.resize((logo_size, logo_size))
                pos = ((img.size[0] - logo_size) // 2, (img.size[1] - logo_size) // 2)
                img.paste(logo, pos)
            
            save_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
                initialfile="qr_code.png"
            )
            
            if save_path:
                img.save(save_path)
                self.url_status_label.config(text=f"Saved: {os.path.basename(save_path)}")
                messagebox.showinfo("Success", f"QR Code saved to:\n{save_path}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate QR code:\n{str(e)}")
            
    def generate_wifi_qr(self):
        ssid = self.ssid_entry.get().strip()
        
        if not ssid:
            messagebox.showerror("Error", "Please enter network name (SSID)")
            return
            
        security = self.security_type.get()
        password = self.wifi_password_entry.get()
        
        if security != "nopass" and not password:
            messagebox.showerror("Error", "Please enter password for secured network")
            return
            
        # Build WiFi QR code data string
        # Format: WIFI:T:WPA;S:MyNetwork;P:MyPassword;H:false;;
        wifi_data = f"WIFI:T:{security};S:{ssid};"
        
        if security != "nopass":
            wifi_data += f"P:{password};"
            
        if self.is_hidden.get():
            wifi_data += "H:true;"
            
        wifi_data += ";"
        
        try:
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=4,
            )
            qr.add_data(wifi_data)
            qr.make(fit=True)
            
            fill = self.wifi_fill_color.get() or "black"
            back = self.wifi_back_color.get() or "white"
            img = qr.make_image(fill_color=fill, back_color=back)
            
            if hasattr(self, 'wifi_logo_path') and self.wifi_logo_path and os.path.exists(self.wifi_logo_path):
                logo = Image.open(self.wifi_logo_path)
                logo_size = 80
                logo = logo.resize((logo_size, logo_size))
                pos = ((img.size[0] - logo_size) // 2, (img.size[1] - logo_size) // 2)
                img.paste(logo, pos)
            
            save_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
                initialfile=f"wifi_{ssid}.png"
            )
            
            if save_path:
                img.save(save_path)
                self.wifi_status_label.config(text=f"Saved: {os.path.basename(save_path)}")
                messagebox.showinfo("Success", f"WiFi QR Code saved to:\n{save_path}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate QR code:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = QRGeneratorApp(root)
    root.mainloop()