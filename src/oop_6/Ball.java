package oop_6;

import java.awt.Color;
import java.awt.Point;
import javax.swing.JPanel;

class Ball extends Thread {
    final Color color;
    final int diameter;
    private final JPanel field;
    private final int maxX;
    private final int maxY;
    private int x;
    private int y;
    private int dx;
    private int dy;

    Ball(String name, JPanel field, int width, int height,
            int x, int y, int dx, int dy, int diameter, Color color) {
        super(name);
        this.field = field;
        this.x = x;
        this.y = y;
        this.dx = dx;
        this.dy = dy;
        this.diameter = diameter;
        this.color = color;
        maxX = width - diameter;
        maxY = height - diameter;
    }

    @Override
    public void run() {
        try {
            while (!isInterrupted()) {
                move();
                field.repaint();
                Thread.sleep(20);
            }
        } catch (InterruptedException e) {
            interrupt();
        }
    }

    private synchronized void move() {
        x += dx;
        y += dy;
        if (x < 0 || x > maxX) {
            dx = -dx;
            x = Math.max(0, Math.min(x, maxX));
        }
        if (y < 0 || y > maxY) {
            dy = -dy;
            y = Math.max(0, Math.min(y, maxY));
        }
    }

    synchronized Point position() {
        return new Point(x, y);
    }
}
