import java.awt.*;
import java.awt.event.*;
import javax.swing.*;

public class Sudoku {
    class Tile extends JButton{
        int r,c;
        Tile (int r, int c){
            this.r=r;
            this.c=c;
        }
    }
    int boardWidth = 600;
    int boardHeight= 650;

    String[] puzzle = {
        "--74916-5",
        "2---6-3-9",
        "-----7-1-",
        "-586----4",
        "--3----9-",
        "--62--187",
        "9-4-7---2",
        "67-83----",
        "81--45---"
    };
    String[] solution = {
        "387491625",
        "241568379",
        "569327418",
        "758619234",
        "123784596",
        "496253187",
        "934176852",
        "675832941",
        "812945763"
    };

    JFrame fen= new JFrame("Sudoku");
    JLabel textLabel = new JLabel(); //etiquette a ajouter au panneau
    JPanel textPAnel = new JPanel();  //panneau du text
    JPanel boardPanel = new JPanel(); //panneau des grilles
    JPanel ButtonsPanel = new JPanel();

    JButton numSelected= null;
    int errors=0;

    Sudoku(){
        fen.setSize(boardWidth,boardHeight);
        fen.setResizable(false);
        fen.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        fen.setLocationRelativeTo(null);
        fen.setLayout(new BorderLayout());

        textLabel.setFont(new Font("Arial",Font.BOLD,30));
        textLabel.setHorizontalAlignment(JLabel.CENTER);
        textLabel.setText("Sudoku: 0");

        textPAnel.add(textLabel);
        fen.add(textPAnel,BorderLayout.NORTH);

        boardPanel.setLayout(new GridLayout(9,9));
        setupTiles();
        fen.add(boardPanel,BorderLayout.CENTER);
        fen.setVisible(true);
        fen.add(ButtonsPanel,BorderLayout.SOUTH);

        ButtonsPanel.setLayout(new GridLayout(1,9));
        setupButtons();

    }
    void setupTiles(){
        for (int r=0;r<9;r++){
            for(int c=0;c<9;c++){
                Tile tile= new Tile(r,c);
                char tileChar=puzzle[r].charAt(c);
                if(tileChar != '-'){
                    tile.setFont(new Font("Arial",Font.BOLD,20));
                    tile.setText(String.valueOf(tileChar));
                    tile.setBackground(Color.lightGray);
                }
                else{
                    tile.setFont(new Font("Arial",Font.PLAIN,20));
                    tile.setBackground(Color.WHITE);
                }
                if((r==2 && c==2)||(r==2 && c==5)||(r==5 && c==5)||(r==5 && c==2)){
                    tile.setBorder(BorderFactory.createMatteBorder(1,1,5,5,Color.BLACK));
                }
                else if(r==2 || r==5){
                    tile.setBorder(BorderFactory.createMatteBorder(1,1,5,1,Color.BLACK));
                }
                else if(c==2 || c==5){
                    tile.setBorder(BorderFactory.createMatteBorder(1,1,1,5,Color.BLACK));
                }
                else{
                    tile.setBorder(BorderFactory.createLineBorder(Color.black));
                }
                tile.setFocusable(false);
                boardPanel.add(tile);

                tile.addActionListener( new ActionListener(){
                    public void actionPerformed(ActionEvent ev){
                        Tile tile=(Tile)ev.getSource();
                        int r = tile.r;
                        int c = tile.c;
                        if(numSelected != null){
                            if(tile.getText()!=""){
                                return;
                            }
                            String numSelcetedText=numSelected.getText();
                            String tileSolution = String.valueOf(solution[r].charAt(c));
                            if(tileSolution.equals(numSelcetedText)){
                                tile.setText(numSelcetedText);
                            }
                            else{
                                errors+=1;
                                textLabel.setText("Sudoku: "+ String.valueOf(errors));

                            }
                        }
                    }
                });

            }
        }
    }
    public void setupButtons(){
        for(int i=1;i<10;i++){
            JButton button = new JButton();
            button.setFont(new Font("Arial",Font.BOLD,20));
            button.setText(String.valueOf(i));
            button.setFocusable(false);
            button.setBackground(Color.white);
            ButtonsPanel.add(button);

            button.addActionListener(new ActionListener(){
                public void actionPerformed(ActionEvent ev){
                    JButton button =(JButton)ev.getSource();
                    if(numSelected!=null){
                        numSelected.setBackground(Color.white);
                    }
                    numSelected= button;
                    numSelected.setBackground(Color.lightGray);
                }
            });
        }
    }

}
