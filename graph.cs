using System;
using System.Collections.Generic;
using System.Linq;

class Node
{
    public string Name { get; }
    public List<Node> Neighbors { get; } = new List<Node>();
    public string? Color { get; set; }

    public Node(string name) => Name = name;

    public void AddNeighbor(Node node)
    {
        if (!Neighbors.Contains(node))
        {
            Neighbors.Add(node);
            node.Neighbors.Add(this);
        }
    }
}

class Graph
{
    public Dictionary<string, Node> Nodes { get; } = new Dictionary<string, Node>();

    public void AddNode(string name)
    {
        if (!Nodes.ContainsKey(name))
            Nodes[name] = new Node(name);
    }

    public void AddEdge(string a, string b)
    {
        Nodes[a].AddNeighbor(Nodes[b]);
    }

    public bool IsValidColor(Node node, string color)
    {
        foreach (var neighbor in node.Neighbors)
            if (neighbor.Color == color)
                return false;
        return true;
    }

    public Node? SelectUnassignedNode()
    {
        var unassigned = Nodes.Values.Where(n => n.Color == null).ToList();
        if (unassigned.Count == 0) return null;
        return unassigned.OrderBy(n => n.Neighbors.Count).First();
    }

    public bool Backtrack(string[] colors)
    {
        var node = SelectUnassignedNode();
        if (node == null) return true;

        foreach (var color in colors)
        {
            if (IsValidColor(node, color))
            {
                node.Color = color;
                if (Backtrack(colors)) return true;
                node.Color = null;
            }
        }
        return false;
    }

    public bool Solve(string[] colors) => Backtrack(colors);

    public static Graph BuildUsMap()
    {
        var g = new Graph();
        var states = new[] { "WA", "OR", "CA", "NV", "ID", "UT", "AZ", "MT", "WY", "CO", "NM" };
        foreach (var s in states) g.AddNode(s);

        var edges = new (string, string)[]
        {
            ("WA", "OR"), ("OR", "CA"), ("CA", "NV"), ("NV", "UT"),
            ("UT", "CO"), ("CO", "NM"), ("NM", "AZ"), ("AZ", "CA"),
            ("ID", "WA"), ("ID", "OR"), ("ID", "NV"), ("ID", "UT"),
            ("MT", "ID"), ("MT", "WY"), ("WY", "CO"), ("WY", "UT")
        };
        foreach (var (a, b) in edges) g.AddEdge(a, b);
        return g;
    }
}

class Program
{
    static void Main()
    {
        var graph = Graph.BuildUsMap();
        var colors = new[] { "Red", "Green", "Blue", "Yellow" };

        if (graph.Solve(colors))
        {
            foreach (var (name, node) in graph.Nodes)
                Console.WriteLine($"{name}: {node.Color}");
        }
        else
        {
            Console.WriteLine("No solution found");
        }
    }
}
