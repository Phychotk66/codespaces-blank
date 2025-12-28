#!/usr/bin/env python3
"""
Simple GUI for Turkey VoIP demos
- Test: show `test.py` and run the automatic demo (`--demo`)
- Real: open account setup form (save to .env) and run `mai.py`

Usage: python gui.py
"""

import threading
import subprocess
import sys
import os
import webbrowser
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText

ROOT = Path(__file__).parent.resolve()
TEST_PY = ROOT / 'test.py'
MAI_PY = ROOT / 'mai.py'
ZOIPER_DOC = ROOT / 'ZOIPER_SETUP.md'
ENV_FILE = ROOT / '.env'


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Turkey VoIP - Client Test GUI')
        self.geometry('900x600')

        top = ttk.Frame(self)
        top.pack(fill='x', padx=10, pady=8)

        ttk.Label(top, text='Turkey VoIP — Client GUI', font=('Segoe UI', 14, 'bold')).pack(side='left')

        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill='x', padx=10, pady=6)

        self.test_btn = ttk.Button(btn_frame, text='Test (Local Simulator)', command=self.open_test_window)
        self.test_btn.pack(side='left', padx=(0, 6))

        self.real_btn = ttk.Button(btn_frame, text='Real (Zoiper Account)', command=self.open_real_window)
        self.real_btn.pack(side='left')

        self.open_zoiper_btn = ttk.Button(btn_frame, text='Open Zoiper Guide', command=self.open_zoiper_guide)
        self.open_zoiper_btn.pack(side='left', padx=(10, 0))

        self.log = ScrolledText(self, height=30)
        self.log.pack(fill='both', expand=True, padx=10, pady=(6, 10))
        self.log.configure(state='disabled')

    def log_write(self, text):
        self.log.configure(state='normal')
        self.log.insert('end', text)
        self.log.see('end')
        self.log.configure(state='disabled')

    # ---------------- TEST FLOW ----------------
    def open_test_window(self):
        win = tk.Toplevel(self)
        win.title('Test: Local Simulator')
        win.geometry('700x520')

        # File viewer
        code_frame = ttk.Frame(win)
        code_frame.pack(fill='both', expand=True, padx=8, pady=8)

        code_text = ScrolledText(code_frame)
        code_text.pack(fill='both', expand=True)
        try:
            code = TEST_PY.read_text()
        except Exception as e:
            code = f'Could not read {TEST_PY}: {e}'
        code_text.insert('1.0', code)
        code_text.configure(state='disabled')

        btns = ttk.Frame(win)
        btns.pack(fill='x', padx=8, pady=(0,8))

        run_btn = ttk.Button(btns, text='Run Demo (automated)', command=self.run_test_demo)
        run_btn.pack(side='left')

        close_btn = ttk.Button(btns, text='Close', command=win.destroy)
        close_btn.pack(side='right')

    def run_test_demo(self):
        # Run `python test.py --demo` in background and stream output
        if not TEST_PY.exists():
            messagebox.showerror('Error', f'{TEST_PY} not found')
            return

        def worker():
            self.log_write('\n--- Running test.py --demo ---\n')
            cmd = [sys.executable, str(TEST_PY), '--demo']
            p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            for line in p.stdout:
                self.log_write(line)
            p.wait()
            self.log_write(f'--- test.py exited with {p.returncode} ---\n')

        threading.Thread(target=worker, daemon=True).start()

    # ---------------- REAL FLOW ----------------
    def open_real_window(self):
        win = tk.Toplevel(self)
        win.title('Real: Zoiper / SIP Account Setup')
        win.geometry('560x420')

        frm = ttk.Frame(win)
        frm.pack(fill='both', expand=True, padx=10, pady=10)

        labels = [
            ('SIP Server', 'SIP_SERVER'),
            ('SIP Port', 'SIP_PORT'),
            ('Username', 'SIP_USERNAME'),
            ('Password', 'SIP_PASSWORD'),
            ('Caller ID', 'SIP_CALLER_ID'),
            ('Outbound Proxy', 'SIP_OUTBOUND_PROXY')
        ]

        self.real_vars = {}
        r = 0
        for label, key in labels:
            ttk.Label(frm, text=label).grid(row=r, column=0, sticky='w', pady=6)
            ent = ttk.Entry(frm, width=40, show='*' if 'PASSWORD' in key else '')
            ent.grid(row=r, column=1, sticky='w', padx=8)
            self.real_vars[key] = ent
            r += 1

        # load existing .env if present
        load_btn = ttk.Button(frm, text='Load .env', command=self.load_env)
        load_btn.grid(row=r, column=0, pady=12)

        save_btn = ttk.Button(frm, text='Save to .env', command=self.save_env)
        save_btn.grid(row=r, column=1, sticky='w')
        r += 1

        run_btn = ttk.Button(frm, text='Save & Run (mai.py)', command=self.save_and_run_mai)
        run_btn.grid(row=r, column=0, pady=(6,0))

        open_zoiper = ttk.Button(frm, text='Open Zoiper Guide', command=self.open_zoiper_guide)
        open_zoiper.grid(row=r, column=1, sticky='w')

    def load_env(self):
        if not ENV_FILE.exists():
            messagebox.showinfo('Info', '.env not found')
            return
        from dotenv import dotenv_values
        vals = dotenv_values(ENV_FILE)
        for key, ent in self.real_vars.items():
            ent.delete(0, 'end')
            if key in vals and vals[key] is not None:
                ent.insert(0, vals[key])
        messagebox.showinfo('Info', '.env loaded')

    def save_env(self):
        lines = []
        for key, ent in self.real_vars.items():
            val = ent.get().strip()
            if val:
                lines.append(f'{key}={val}')
        if lines:
            # backup existing env
            if ENV_FILE.exists():
                (ROOT / '.env.bak').write_text(ENV_FILE.read_text())
            ENV_FILE.write_text('\n'.join(lines) + '\n')
            messagebox.showinfo('Saved', f'.env written ({ENV_FILE})')
        else:
            messagebox.showwarning('Empty', 'No values to save')

    def save_and_run_mai(self):
        self.save_env()
        if not MAI_PY.exists():
            messagebox.showerror('Error', f'{MAI_PY} not found')
            return

        def worker():
            self.log_write('\n--- Running mai.py ---\n')
            cmd = [sys.executable, str(MAI_PY)]
            p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            for line in p.stdout:
                self.log_write(line)
            p.wait()
            self.log_write(f'--- mai.py exited with {p.returncode} ---\n')

        threading.Thread(target=worker, daemon=True).start()

    def open_zoiper_guide(self):
        if ZOIPER_DOC.exists():
            webbrowser.open(f'file://{ZOIPER_DOC}')
        else:
            messagebox.showinfo('Zoiper Guide', 'ZOIPER_SETUP.md not found in repo')


if __name__ == '__main__':
    # If running in a headless environment (Codespaces, CI), try to start a virtual display
    display = None
    if 'DISPLAY' not in os.environ:
        try:
            from pyvirtualdisplay import Display
            display = Display(visible=0, size=(1400, 900))
            display.start()
            print('⚙️ Started virtual display (Xvfb) for headless environment')
        except Exception as e:
            print('\nError: no $DISPLAY and could not start virtual display.')
            print('Hint: install Xvfb (sudo apt-get install xvfb) and pyvirtualdisplay (pip install pyvirtualdisplay) or run:')
            print('  xvfb-run -s "-screen 0 1400x900x24" python3 gui.py\n')
            print(f'Debug: {e}\n')
            sys.exit(1)

    try:
        app = App()
        app.mainloop()
    except Exception as e:
        # Provide a clearer message when Tk can't start (common in headless environments)
        print('\n⚠️ GUI failed to start:')
        print(e)
        print('\nIf you are running in a headless environment (Codespaces, Docker, CI), run the GUI with a virtual display:')
        print('  sudo apt-get install xvfb && pip install pyvirtualdisplay')
        print('  xvfb-run -s "-screen 0 1400x900x24" python3 gui.py')
    finally:
        if display:
            display.stop()
            print('⚙️ Stopped virtual display')
