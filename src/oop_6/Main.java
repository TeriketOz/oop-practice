package oop_6;

import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Dimension;
import java.awt.Graphics;
import java.awt.Graphics2D;
import java.awt.Point;
import java.awt.RenderingHints;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;
import javax.swing.BorderFactory;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.SwingUtilities;

public class Main {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(Main::createWindow);
    }

    private static void createWindow() {
        JFrame frame = new JFrame("Работа 6. Движение объектов");
        BallPanel field = new BallPanel();
        JLabel legend = new JLabel("Три мяча движутся в трёх отдельных потоках");
        legend.setBorder(BorderFactory.createEmptyBorder(8, 10, 8, 10));
        frame.add(field, BorderLayout.CENTER);
        frame.add(legend, BorderLayout.SOUTH);
        frame.addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosed(WindowEvent event) {
                field.stopBalls();
            }
        });
        frame.setDefaultCloseOperation(JFrame.DISPOSE_ON_CLOSE);
        frame.setResizable(false);
        frame.pack();
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);
        field.startBalls();
    }
}

class BallPanel extends JPanel {
    private static final int WIDTH = 590;
    private static final int HEIGHT = 340;
    private final Ball[] balls;

    BallPanel() {
        setPreferredSize(new Dimension(WIDTH, HEIGHT));
        setBackground(new Color(42, 52, 70));
        balls = new Ball[] {
            new Ball("Ball-1", this, WIDTH, HEIGHT, 35, 40, 3, 2, 35, new Color(252, 183, 85)),
            new Ball("Ball-2", this, WIDTH, HEIGHT, 245, 100, -4, 3, 25, new Color(106, 223, 208)),
            new Ball("Ball-3", this, WIDTH, HEIGHT, 435, 220, 2, -4, 44, new Color(198, 173, 255))
        };
    }

    void startBalls() {
        for (Ball ball : balls) {
            ball.start();
        }
    }

    void stopBalls() {
        for (Ball ball : balls) {
            ball.interrupt();
        }
    }

    @Override
    protected void paintComponent(Graphics graphics) {
        super.paintComponent(graphics);
        Graphics2D g = (Graphics2D) graphics.create();
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        for (Ball ball : balls) {
            Point position = ball.position();
            g.setColor(ball.color);
            g.fillOval(position.x, position.y, ball.diameter, ball.diameter);
        }
        g.dispose();
    }
}
