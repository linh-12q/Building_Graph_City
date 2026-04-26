import heapq
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class CambodiaCityNavigationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Graph-Based City Navigation - Cambodia")

        self.root.geometry("1450x840")
        self.root.minsize(1280, 760)

        self.city_layout = {
            "Phnom Penh": (0.42, 0.56),
            "Banteay Meanchey": (0.08, 0.18),
            "Battambang": (0.18, 0.30),
            "Kampong Cham": (0.58, 0.42),
            "Kampong Chhnang": (0.33, 0.48),
            "Kampong Speu": (0.30, 0.66),
            "Kampong Thom": (0.46, 0.27),
            "Kampot": (0.38, 0.92),
            "Kandal": (0.48, 0.63),
            "Kep": (0.46, 0.96),
            "Koh Kong": (0.12, 0.64),
            "Kratié": (0.72, 0.32),
            "Mondulkiri": (0.90, 0.30),
            "Oddar Meanchey": (0.28, 0.10),
            "Pailin": (0.12, 0.38),
            "Preah Sihanouk": (0.22, 0.86),
            "Preah Vihear": (0.62, 0.12),
            "Prey Veng": (0.62, 0.58),
            "Pursat": (0.26, 0.46),
            "Ratanakiri": (0.88, 0.16),
            "Siem Reap": (0.36, 0.17),
            "Stung Treng": (0.76, 0.12),
            "Svay Rieng": (0.80, 0.60),
            "Takéo": (0.46, 0.80),
            "Tboung Khmum": (0.74, 0.44),
        }

        self.roads = [
            ("Banteay Meanchey", "Battambang", 110),
            ("Banteay Meanchey", "Oddar Meanchey", 130),
            ("Battambang", "Pailin", 85),
            ("Battambang", "Pursat", 115),
            ("Battambang", "Siem Reap", 165),
            ("Oddar Meanchey", "Siem Reap", 125),
            ("Oddar Meanchey", "Preah Vihear", 235),
            ("Siem Reap", "Kampong Thom", 150),
            ("Siem Reap", "Preah Vihear", 210),
            ("Kampong Thom", "Preah Vihear", 170),
            ("Kampong Thom", "Stung Treng", 245),
            ("Kampong Thom", "Kampong Cham", 170),
            ("Preah Vihear", "Stung Treng", 210),
            ("Stung Treng", "Ratanakiri", 145),
            ("Stung Treng", "Kratié", 140),
            ("Ratanakiri", "Mondulkiri", 260),
            ("Mondulkiri", "Kratié", 230),
            ("Mondulkiri", "Tboung Khmum", 260),
            ("Kratié", "Tboung Khmum", 120),
            ("Kratié", "Kampong Cham", 180),
            ("Tboung Khmum", "Kampong Cham", 75),
            ("Tboung Khmum", "Prey Veng", 150),
            ("Kampong Cham", "Phnom Penh", 125),
            ("Kampong Cham", "Prey Veng", 110),
            ("Prey Veng", "Svay Rieng", 95),
            ("Prey Veng", "Kandal", 90),
            ("Phnom Penh", "Kandal", 20),
            ("Phnom Penh", "Kampong Chhnang", 95),
            ("Phnom Penh", "Kampong Speu", 65),
            ("Phnom Penh", "Takéo", 80),
            ("Phnom Penh", "Pursat", 190),
            ("Kandal", "Takéo", 70),
            ("Kandal", "Prey Veng", 90),
            ("Kampong Chhnang", "Pursat", 85),
            ("Kampong Chhnang", "Kampong Speu", 110),
            ("Pursat", "Koh Kong", 180),
            ("Kampong Speu", "Koh Kong", 185),
            ("Kampong Speu", "Preah Sihanouk", 175),
            ("Kampong Speu", "Takéo", 110),
            ("Takéo", "Kampot", 70),
            ("Kampot", "Kep", 25),
            ("Kampot", "Preah Sihanouk", 105),
            ("Preah Sihanouk", "Koh Kong", 240),
        ]

        self.graph = self.build_graph()
        self.highlighted_path = []
        self.last_distance = 0

        self.build_ui()
        self.draw_graph()

    def build_graph(self):
        graph = {city: {} for city in self.city_layout}
        for city1, city2, distance in self.roads:
            graph[city1][city2] = distance
            graph[city2][city1] = distance
        return graph

    def build_ui(self):
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(1, weight=1)

        header = ctk.CTkFrame(
            self.root,
            fg_color="#1D4ED8",
            corner_radius=0,
            height=90
        )
        header.grid(row=0, column=0, columnspan=2, sticky="ew")
        header.grid_propagate(False)

        title_label = ctk.CTkLabel(
            header,
            text="Graph-Based City Navigation - Cambodia",
            font=ctk.CTkFont(size=34, weight="bold"),
            text_color="white"
        )
        title_label.place(relx=0.5, rely=0.5, anchor="center")

        left_panel = ctk.CTkFrame(
            self.root,
            width=320,
            corner_radius=0,
            fg_color="#EEF4FF"
        )
        left_panel.grid(row=1, column=0, sticky="nsew")
        left_panel.grid_propagate(False)

        ctk.CTkLabel(
            left_panel,
            text="Choose Route",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#1E3A8A"
        ).pack(anchor="w", padx=24, pady=(28, 6))

        ctk.CTkLabel(
            left_panel,
            text="Select a starting place and destination.",
            font=ctk.CTkFont(size=14),
            text_color="#475569"
        ).pack(anchor="w", padx=24, pady=(0, 24))

        ctk.CTkLabel(
            left_panel,
            text="Start Place",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#0F172A"
        ).pack(anchor="w", padx=24, pady=(0, 8))

        city_names = list(self.city_layout.keys())

        self.start_combo = ctk.CTkComboBox(
            left_panel,
            values=city_names,
            width=260,
            height=42,
            corner_radius=12,
            state="readonly",
            fg_color="white",
            border_color="#BFDBFE",
            button_color="#60A5FA",
            button_hover_color="#3B82F6",
            dropdown_fg_color="white",
            dropdown_hover_color="#EFF6FF",
            text_color="#0F172A"
        )
        self.start_combo.pack(anchor="w", padx=24, pady=(0, 18))

        ctk.CTkLabel(
            left_panel,
            text="Destination Place",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#0F172A"
        ).pack(anchor="w", padx=24, pady=(0, 8))

        self.end_combo = ctk.CTkComboBox(
            left_panel,
            values=city_names,
            width=260,
            height=42,
            corner_radius=12,
            state="readonly",
            fg_color="white",
            border_color="#BFDBFE",
            button_color="#60A5FA",
            button_hover_color="#3B82F6",
            dropdown_fg_color="white",
            dropdown_hover_color="#EFF6FF",
            text_color="#0F172A"
        )
        self.end_combo.pack(anchor="w", padx=24, pady=(0, 22))

        ctk.CTkButton(
            left_panel,
            text="Find Shortest Path",
            width=260,
            height=46,
            corner_radius=14,
            font=ctk.CTkFont(size=15, weight="bold"),
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.find_shortest_path
        ).pack(anchor="w", padx=24, pady=(0, 12))

        ctk.CTkButton(
            left_panel,
            text="Reset",
            width=260,
            height=46,
            corner_radius=14,
            font=ctk.CTkFont(size=15, weight="bold"),
            fg_color="#E2E8F0",
            hover_color="#CBD5E1",
            text_color="#0F172A",
            command=self.reset_app
        ).pack(anchor="w", padx=24)

        center = ctk.CTkFrame(self.root, fg_color="#F8FAFC", corner_radius=0)
        center.grid(row=1, column=1, sticky="nsew", padx=18, pady=18)
        center.grid_columnconfigure(0, weight=1)
        center.grid_rowconfigure(1, weight=1)

        top_cards = ctk.CTkFrame(center, fg_color="transparent")
        top_cards.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        top_cards.grid_columnconfigure((0, 1, 2), weight=1)

        self.make_card(top_cards, 0, "Places", str(len(self.city_layout)), "#DBEAFE", "#1D4ED8")
        self.make_card(top_cards, 1, "Roads", str(len(self.roads)), "#DCFCE7", "#15803D")
        self.distance_card = self.make_card(top_cards, 2, "Distance", "-- km", "#FEE2E2", "#DC2626")

        map_card = ctk.CTkFrame(center, fg_color="white", corner_radius=20)
        map_card.grid(row=1, column=0, sticky="nsew")
        map_card.grid_columnconfigure(0, weight=1)
        map_card.grid_rowconfigure(1, weight=1)

        top_map = ctk.CTkFrame(map_card, fg_color="transparent")
        top_map.grid(row=0, column=0, sticky="ew", padx=20, pady=(18, 8))
        top_map.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            top_map,
            text="Cambodia Route Map",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#0F172A"
        ).grid(row=0, column=0, sticky="w")

        canvas_holder = ctk.CTkFrame(map_card, fg_color="#F8FAFC", corner_radius=18)
        canvas_holder.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        canvas_holder.grid_columnconfigure(0, weight=1)
        canvas_holder.grid_rowconfigure(0, weight=1)

        self.canvas = tk.Canvas(
            canvas_holder,
            bg="#F8FAFC",
            highlightthickness=0
        )
        self.canvas.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        self.canvas.bind("<Configure>", lambda e: self.draw_graph())

    def make_card(self, parent, column, title, value, dot_color, value_color):
        card = ctk.CTkFrame(parent, fg_color="white", corner_radius=18, height=95)
        card.grid(row=0, column=column, sticky="ew", padx=6)
        card.grid_propagate(False)

        dot = ctk.CTkFrame(card, width=14, height=14, corner_radius=20, fg_color=dot_color)
        dot.place(x=18, y=18)

        ctk.CTkLabel(
            card,
            text=title,
            font=ctk.CTkFont(size=14),
            text_color="#64748B"
        ).place(x=40, y=12)

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=value_color
        )
        value_label.place(x=18, y=42)

        return value_label

    def dijkstra(self, start, end):
        distances = {city: float("inf") for city in self.graph}
        previous = {city: None for city in self.graph}
        distances[start] = 0

        queue = [(0, start)]

        while queue:
            current_distance, current_city = heapq.heappop(queue)

            if current_distance > distances[current_city]:
                continue

            if current_city == end:
                break

            for neighbor, weight in self.graph[current_city].items():
                new_distance = current_distance + weight
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = current_city
                    heapq.heappush(queue, (new_distance, neighbor))

        if distances[end] == float("inf"):
            return [], float("inf")

        path = []
        current = end
        while current is not None:
            path.append(current)
            current = previous[current]

        path.reverse()
        return path, distances[end]

    def draw_graph(self):
        self.canvas.delete("all")

        canvas_width = max(self.canvas.winfo_width(), 1100)
        canvas_height = max(self.canvas.winfo_height(), 700)

        left_margin = 80
        top_margin = 80
        right_margin = 80
        bottom_margin = 80

        usable_width = canvas_width - left_margin - right_margin
        usable_height = canvas_height - top_margin - bottom_margin

        city_positions = {}
        for city, (rx, ry) in self.city_layout.items():
            x = left_margin + (rx * usable_width)
            y = top_margin + (ry * usable_height)
            city_positions[city] = (x, y)

        self.canvas.create_text(
            canvas_width / 2,
            35,
            text="Interactive Cambodia Route Map",
            font=("Segoe UI", 24, "bold"),
            fill="#0F172A"
        )

        highlighted_edges = set()
        for i in range(len(self.highlighted_path) - 1):
            edge = tuple(sorted((self.highlighted_path[i], self.highlighted_path[i + 1])))
            highlighted_edges.add(edge)

        for city1, city2, distance in self.roads:
            x1, y1 = city_positions[city1]
            x2, y2 = city_positions[city2]
            edge_key = tuple(sorted((city1, city2)))

            if edge_key in highlighted_edges:
                line_color = "#EF4444"
                line_width = 5
                distance_color = "#DC2626"
            else:
                line_color = "#CBD5E1"
                line_width = 2
                distance_color = "#64748B"

            self.canvas.create_line(
                x1, y1, x2, y2,
                fill=line_color,
                width=line_width,
                smooth=True
            )

            if edge_key in highlighted_edges:
                mid_x = (x1 + x2) / 2
                mid_y = (y1 + y2) / 2

                self.canvas.create_oval(
                    mid_x - 20, mid_y - 13,
                    mid_x + 20, mid_y + 13,
                    fill="white",
                    outline=""
                )

                self.canvas.create_text(
                    mid_x, mid_y,
                    text=str(distance),
                    fill=distance_color,
                    font=("Segoe UI", 10, "bold")
                )

        short_names = {
            "Phnom Penh": "PP",
            "Banteay Meanchey": "BM",
            "Battambang": "BB",
            "Kampong Cham": "KC",
            "Kampong Chhnang": "KCH",
            "Kampong Speu": "KSP",
            "Kampong Thom": "KT",
            "Kampot": "KP",
            "Kandal": "KD",
            "Kep": "KE",
            "Koh Kong": "KK",
            "Kratié": "KR",
            "Mondulkiri": "MK",
            "Oddar Meanchey": "OM",
            "Pailin": "PL",
            "Preah Sihanouk": "PS",
            "Preah Vihear": "PV",
            "Prey Veng": "PVG",
            "Pursat": "PST",
            "Ratanakiri": "RK",
            "Siem Reap": "SR",
            "Stung Treng": "ST",
            "Svay Rieng": "SVR",
            "Takéo": "TK",
            "Tboung Khmum": "TKM",
        }

        for city, (x, y) in city_positions.items():
            if city in self.highlighted_path:
                shadow = "#BBF7D0"
                fill = "#22C55E"
                outline = "#15803D"
            else:
                shadow = "#BFDBFE"
                fill = "#3B82F6"
                outline = "#1D4ED8"

            self.canvas.create_oval(
                x - 28, y - 28, x + 28, y + 28,
                fill=shadow,
                outline=""
            )

            self.canvas.create_oval(
                x - 22, y - 22, x + 22, y + 22,
                fill=fill,
                outline=outline,
                width=2
            )

            self.canvas.create_text(
                x,
                y,
                text=short_names.get(city, city[:2].upper()),
                fill="white",
                font=("Segoe UI", 10, "bold")
            )

            label_y = y + 38
            self.canvas.create_rectangle(
                x - 48, label_y - 10, x + 48, label_y + 10,
                fill="white",
                outline=""
            )

            self.canvas.create_text(
                x,
                label_y,
                text=city,
                fill="#0F172A",
                font=("Segoe UI", 8, "bold")
            )

    def find_shortest_path(self):
        start = self.start_combo.get()
        end = self.end_combo.get()

        if not start or not end:
            messagebox.showwarning("Missing Input", "Please choose both places.")
            return

        if start == end:
            self.highlighted_path = [start]
            self.last_distance = 0
            self.distance_card.configure(text="0 km")
            self.draw_graph()
            messagebox.showinfo(
                "Route Result",
                f"Shortest Path:\n{start}\n\nTotal Distance:\n0 km"
            )
            return

        path, total_distance = self.dijkstra(start, end)

        if path:
            self.highlighted_path = path
            self.last_distance = total_distance
            self.distance_card.configure(text=f"{total_distance} km")
            self.draw_graph()

            route_text = " → ".join(path)
            messagebox.showinfo(
                "Route Result",
                f"Shortest Path:\n{route_text}\n\nTotal Distance:\n{total_distance} km"
            )
        else:
            self.highlighted_path = []
            self.last_distance = 0
            self.distance_card.configure(text="-- km")
            self.draw_graph()
            messagebox.showwarning("Route Result", "No route found.")

    def reset_app(self):
        self.start_combo.set("")
        self.end_combo.set("")
        self.highlighted_path = []
        self.last_distance = 0
        self.distance_card.configure(text="-- km")
        self.draw_graph()


if __name__ == "__main__":
    root = ctk.CTk()
    app = CambodiaCityNavigationApp(root)
    root.mainloop()